from django.urls import path
from .import views

urlpatterns = [
    path('login', views.login_view, name='login'),
    path('logout', views.logout_view, name='logout'),
    path('profile/<int:pk>', views.profile_view, name='profile'),
    path('profile_list', views.profile_list, name='profile_list'),
]
