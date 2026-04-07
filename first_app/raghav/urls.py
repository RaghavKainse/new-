from django.urls import path
from raghav import views

urlpatterns = [
    path('home/', views.home),
]
