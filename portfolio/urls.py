from django.urls import path
from . import  views
urlpatterns = [
    path('', views.home, name='home' ),
    path('projets/liste/', views.projet_list,  name='liste'),
]