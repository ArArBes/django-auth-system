from django.urls import path

from .views import ProfileGetView, ProfileUpdateView, ProfileDeleteView, RolePermissionsView, ProfileUpdateRoleView

urlpatterns = [

    path('get/me', ProfileGetView.as_view(), name='get-profile'),
    path('get/<int:pk>/', ProfileGetView.as_view(), name='get-profile-pk'),
    path('update/', ProfileUpdateView.as_view(), name='update-profile'),
    path('update/<int:pk>/', ProfileUpdateView.as_view(), name='update-profile-pk'),
    path('delete/', ProfileDeleteView.as_view(), name='delete-profile'),
    path('roles/', RolePermissionsView.as_view(), name='role-permissions'),
    path('role/<int:pk>', ProfileUpdateRoleView.as_view(), name='role-update')
]
