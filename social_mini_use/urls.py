from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns=[
    path('',views.feed,name='feed'),
    path('register/',views.register,name='register'),
    path('login/',auth_views.LoginView.as_view(),name='login'),
    path('logout/',auth_views.LogoutView.as_view(),name='logout'),
    path('profile/<str:username>/',views.profile_view,name='profile'),
    path('post/<int:pk>/comment',views.add_comment,name='add_comment'),
    path('post/<int:pk>/like/',views.toggle_like,name='like'),
    path('profile/<str:username>/follow/',views.toggle_follow,name='follow'),
    
]