from django.urls import path
from .views import PizzaSerializer, PizzaRetrieveUpdateDestroyView, PizzaListCreateView

urlpatterns = [
    path("", PizzaListCreateView.as_view()),
    path("/<int:pk>", PizzaRetrieveUpdateDestroyView.as_view()),
]