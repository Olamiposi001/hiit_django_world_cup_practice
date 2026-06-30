from django.urls import path
from worldcup_APP import views

urlpatterns = [
    path('', views.home),
    path('about', views.about),
    path('google', views.gotogoogle),
    path('users', views.my_users)
]