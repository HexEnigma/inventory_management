from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAuthenticatedOrReadOnly(BasePermission):
    """
    Read-only access is allowed to anyone (unauthenticated included).
    Write access (POST, PUT, PATCH, DELETE) requires authentication.

    Applied to: Product views and Invoice views.
    This satisfies the assignment requirement:
    'Only authorized users can modify products and invoices.'
    """

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            # SAFE_METHODS = GET, HEAD, OPTIONS — always allowed
            return True
        # Any write method requires a logged-in user
        return bool(request.user and request.user.is_authenticated)