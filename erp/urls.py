"""
URL configuration for erp project.
"""
from django.contrib import admin
from django.urls import path
from core.views import (
    dashboard_view, AssetListView, MaintenanceCreateView,
    HomeView, AssetDetailView, register_view, login_view, logout_view,
    AssetCreateView, AssetUpdateView
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('assets/', AssetListView.as_view(), name='asset_list'),
    path('assets/new/', AssetCreateView.as_view(), name='asset_create'),
    path('asset/<uuid:pk>/', AssetDetailView.as_view(), name='asset_detail'),
    path('asset/<uuid:pk>/edit/', AssetUpdateView.as_view(), name='asset_edit'),
    path('asset/<uuid:pk>/maintain/', MaintenanceCreateView.as_view(), name='maintenance_create'),
    path('', HomeView.as_view(), name='home'),
]
