from django.urls import path
from . import views

urlpatterns = [
    path('', views.PostListView.as_view(), name='home'),
    path('post/new/', views.PostCreateView.as_view(), name='post-create'),
    path('post/<slug:slug>/', views.PostDetailView.as_view(), name='post-detail'),
    path('post/<slug:slug>/update/', views.PostUpdateView.as_view(), name='post-update'),
    path('post/<slug:slug>/delete/', views.PostDeleteView.as_view(), name='post-delete'),
    path('post/<slug:slug>/comment/', views.add_comment, name='add-comment'),
    path('comment/<int:comment_id>/approve/', views.approve_comment, name='approve-comment'),
    path('category/new/', views.CategoryCreateView.as_view(), name='category-create'),
]