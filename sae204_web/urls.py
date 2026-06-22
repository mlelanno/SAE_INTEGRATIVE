from django.contrib import admin
from django.urls import path
from dashboard import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.tableau_bord, name='accueil'),
    path('supprimer/<str:id>/', views.supprimer_capteur, name='supprimer'),
    path('modifier/<str:id>/', views.modifier_capteur, name='modifier'),
]