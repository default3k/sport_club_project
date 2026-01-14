from django.urls import path
from . import views

urlpatterns = [
    path('', views.glavnaya, name='glavnaya'),
    path('sportsmeny/', views.spisok_sportsmenov, name='sportsmeny'),
    path('trenery/', views.spisok_trenerov, name='trenery'),
    path('sorevnovania/', views.spisok_sorevnovanij, name='sorevnovania'),
]