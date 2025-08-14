from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('list/', views.url_list, name='url_list'),
    path('<str:short_code>/', views.redirect_url, name='redirect_url'),
]
