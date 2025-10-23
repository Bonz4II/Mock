from django.urls import path
from . import views

app_name = 'feed'

urlpatterns = [
    path('', views.home_feed, name='home'),
    path('like/<int:post_id>/', views.like_post, name='like_post'),
    path('create/', views.create_post, name='create_post'),
    path('user/<str:username>/', views.user_profile, name='user_profile'),
]