from django.urls import path
from . import views

urlpatterns = [
    # When a user visits the main page, trigger the 'home' view
    path('', views.home, name='home'),
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
]