from django.urls import include, path
from .views import index

urlpatterns = [
    path('', index, name="index"),
    path('boutique/', include("boutique.urls"), name="index"),
    path('admin/', include("admin.urls"), name="index"),
]
