from django.urls import path
from . import views

urlpatterns = [
    path('calculate/', views.calculate, name='calculate'),
    path('result/', views.get_result, name='get_result'),
    path('clear/', views.clear, name='clear'),
    path('calculations/', views.CalculationList.as_view(), name='calculation-list'),
    path('calculations/<int:pk>/', views.CalculationDetail.as_view(), name='calculation-detail'),
]