from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Posts
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/create/', views.post_create, name='post_create'),
    path('post/<int:pk>/update/', views.post_update, name='post_update'),
    path('post/<int:pk>/delete/', views.post_delete, name='post_delete'),

    # Filters
    path('category/<str:category>/', views.posts_by_category, name='posts_by_category'),
    path('tag/<str:tag>/', views.posts_by_tag, name='posts_by_tag'),

    # Authentication
    path('login/', auth_views.LoginView.as_view(
        template_name='blog/login.html',
        redirect_authenticated_user=True
    ), name='login'),

   path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),

    path('register/', views.register, name='register'),
]
