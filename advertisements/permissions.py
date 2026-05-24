from rest_framework.permissions import BasePermission


class IsOwnerOrAdmin(BasePermission):
    """Разрешает изменение и удаление объявления только автору или админу."""

    message = "Изменять или удалять объявление может только автор."

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff
