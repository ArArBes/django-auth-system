from django.urls import path
from .views import RoleListCreateView, RoleDetailView, PermissionListCreateView

urlpatterns = [
    path("roles/", RoleListCreateView.as_view(), name="role-list"),
    path("roles/<int:pk>/", RoleDetailView.as_view(), name="role-detail"),
    path("permissions/", PermissionListCreateView.as_view(), name="permission-list"),
]