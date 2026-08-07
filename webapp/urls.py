from django.urls import path

from . import views

urlpatterns = [
    path('', views.boas_vindas, name='boas_vindas'),
    path('login/', views.EntrarView.as_view(), name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('logout/', views.SairView.as_view(), name='logout'),
]
