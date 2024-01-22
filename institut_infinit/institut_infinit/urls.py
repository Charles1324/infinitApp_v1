from django.urls import include, path


urlpatterns = [
    path('', include("boutique.urls"), name="index"),
    # path('boutique/', include("boutique.urls"), name="boutique-index"),
    # path('services/', include("boutique.urls"), name="services"),
]
