from django.urls import path
from django.shortcuts import redirect
from . import views

urlpatterns = [
    # API路由
    path('api/register/', views.register_view, name='api_register'),
    path('api/login/', views.login_view, name='api_login'),
    path('api/logout/', views.logout_view, name='api_logout'),
    path('api/rooms/', views.index, name='api_rooms'),
    path('api/rooms/create/', views.create_room_view, name='api_create_room'),
    path('api/rooms/<str:room_name>/', views.room, name='api_room'),
    
    # 根路径重定向到外部网站
    path('', lambda request: redirect('https://www.example.com/', permanent=True)),
]