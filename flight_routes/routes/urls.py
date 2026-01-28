from django.urls import path
from .views import *

urlpatterns = [
    path('add/', add_route),
    path('nth/', nth_node),
    path('longest/', longest_node),
    path('shortest/', shortest_between),
]
