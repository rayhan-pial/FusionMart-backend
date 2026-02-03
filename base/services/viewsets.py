from typing import Any

from rest_framework.pagination import LimitOffsetPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT
from rest_framework.viewsets import ModelViewSet


class BaseModelViewSet(ModelViewSet):
    """
    A base viewset to handle common validation and creation
    logic for model views.
    """

    permission_classes = [IsAuthenticated]
    pagination_class = LimitOffsetPagination
    http_method_names = ["get"]

    def get_queryset(self, *args, **kwargs):
        """
        Custom queryset to filter based on query parameters.
        """
        return self.model.objects.filter(*args, **kwargs)

    def list(self, request, *args, **kwargs):
        """Handels list method"""

        # Fetch the queryset
        queryset = self.filter_queryset(self.get_queryset())

        # Check if pagination is applicable
        page = self.paginate_queryset(queryset)
        if page:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        # If no pagination, return all results
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data, status=HTTP_200_OK)

    def create(self, request, *args, **kwargs):
        """
        Handle the creation.
        """
        data = request.data.copy()

        # Validate serializer
        serializer = self.get_serializer(data=data)

        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=HTTP_201_CREATED, headers=headers)

    def retrieve(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """
        Retrieve the object instance
        """
        # Retrieve the object instance
        object_to_retrieve = self.get_object()

        # Serialize and return the object data
        serializer = self.get_serializer(object_to_retrieve)
        return Response(serializer.data, status=HTTP_200_OK)

    def partial_update(self, request, *args, **kwargs):
        """Handle partial update of an object instance."""

        # Retrieve the object instance to be updated
        object_to_patch = self.get_object()

        serializer = self.get_serializer(
            object_to_patch, data=request.data, partial=True
        )
        serializer.is_valid(raise_exception=True)  # Raise an error if data is invalid
        serializer.save()

        # Return a response with the updated serialized data
        return Response(serializer.data, status=HTTP_200_OK)

    def destroy(self, request, *args, **kwargs):
        """
        Handle deletion of an object instance.
        """
        self.get_object().delete()

        return Response(status=HTTP_204_NO_CONTENT)
