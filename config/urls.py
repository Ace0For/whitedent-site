from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from gallery.views import about, home, legal_info, privacy, upload

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('info/', legal_info, name='legal_info'),
    path('privacy/', privacy, name='privacy'),
    path('appointment/', home, name='appointment'),
    path('upload/', upload, name='upload'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
