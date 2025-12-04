
from django.urls import path
from .views import all_detail,get_detail

urlpatterns = [
 
    path("products/",all_detail),
    path('get/<int:pk>/',get_detail),
]
