from django.urls import path
from account.views import register, login_views, logout_views, home_view

urlpatterns = [
    path('', home_view, name= 'dashboard'),
    path('register/', register, name='register'),  # URL for user registration    
    path('login/', login_views, name='login'),  # URL for user login Login is a special keyword function in django that we will import later
    path('logout/', logout_views, name='logout'),  # URL for user logout
]