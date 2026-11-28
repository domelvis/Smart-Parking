from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view) -> bool:
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated
        return bool(
            request.user.is_authenticated
            and (request.user.is_superuser or request.user.role == 'Admin')
        )


class TenantRolePermission(BasePermission):
    allowed_roles = {'Admin', 'Operador', 'Seguranca'}

    def has_permission(self, request, view) -> bool:
        if not request.user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_superuser or request.user.role in self.allowed_roles
