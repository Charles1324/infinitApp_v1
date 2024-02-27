from django.conf import settings
from django.urls import include, path
from django.conf.urls.static import static


urlpatterns = [
    path('', include("boutique.urls"), name="index"),
    path('admin/', include("admin.urls"), name="index"),
    path('caisse/', include("caisse.urls"), name="index"),
   
]
# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)