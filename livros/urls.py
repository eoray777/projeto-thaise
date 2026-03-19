from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('cadastrar/', views.cadastrar, name='cadastrar'),
    path('listar/', views.listar, name='listar'),
    path('consultar/', views.consultar, name='consultar'),
    path('deletar/<int:id>/', views.deletar, name='deletar'),
    path('detalhes/<int:id>/', views.detalhes, name='detalhes'),
    path('sobre/', views.sobre, name='sobre'),
    path('contato/', views.contato, name='contato'),
    path('confirmacao/', views.confirmacao, name='confirmacao')
]