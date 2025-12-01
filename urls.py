# SalamandraProject/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings # <--- ДОДАНО
from django.conf.urls.static import static # <--- ДОДАНО

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main_app.urls')), # <--- Включаємо маршрути main_app
]

# Обслуговування статичних та медіафайлів у режимі розробки
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)