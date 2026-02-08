from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CategoryListAV, CategoryDetailAV,
    TagListAV, TagDetailAV,
    PostListAV, PostDetailAV, UserRegistrationView
)


urlpatterns = [
    # Category URLs
    path('categories/', CategoryListAV.as_view(), name='category-list'),
    path('categories/<int:pk>/', CategoryDetailAV.as_view(), name='category-detail'),

    # Tag URLs
    path('tags/', TagListAV.as_view(), name='tag-list'),
    path('tags/<int:pk>/', TagDetailAV.as_view(), name='tag-detail'),

    # Post URLs
    path('posts/', PostListAV.as_view(), name='post-list'),
    path('posts/<int:pk>/', PostDetailAV.as_view(), name='post-detail'),
    # Endpoint for registering a new user
    path('register/', UserRegistrationView.as_view(), name='register'),
]