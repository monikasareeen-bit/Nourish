from django.urls import path
from .views import (
    PostListCreateView, PostDetailView,
    LikePostView, CommentListCreateView,
    SavePostView, SavedPostListView
)

urlpatterns = [
    path('posts/', PostListCreateView.as_view(), name='post-list'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('posts/<int:pk>/like/', LikePostView.as_view(), name='post-like'),
    path('posts/<int:pk>/comments/', CommentListCreateView.as_view(), name='post-comments'),
    path('posts/<int:pk>/save/', SavePostView.as_view(), name='post-save'),
    path('saved/', SavedPostListView.as_view(), name='saved-posts'),
]