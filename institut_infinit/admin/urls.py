from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="admin-index"),
    path('dashboard/', views.dashboard, name="admin-dashboard"),
]
