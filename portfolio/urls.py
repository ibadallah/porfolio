from django.urls import path
from . import  views
urlpatterns = [
    path('', views.home, name='home' ),
    path('projets/liste/', views.projet_list,  name='liste'),
    path('projets/<int:projet_id>/', views.projet_detail,  name='projet_detail'),
    path('competence/', views.competence, name='competence'),
    path('contact/', views.contact, name='contact'),
]