from django.urls import include, path


urlpatterns = [
    path('', include("boutique.urls"), name="index"),
    path('admin/', include("admin.urls"), name="index"),
]
