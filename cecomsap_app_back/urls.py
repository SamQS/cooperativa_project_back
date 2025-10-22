from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import View
from django.http import FileResponse
import os

# --- Vista interna para servir el index.html del frontend ---
class FrontendAppView(View):
    def get(self, request):
        # Ruta al index.html del build de Vite
        index_path = os.path.join(settings.BASE_DIR, "dist", "index.html")
        try:
            return FileResponse(open(index_path, "rb"))
        except FileNotFoundError:
            return FileResponse(b"Build frontend no encontrado. Ejecuta 'npm run build'.", status=404)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("cecomsap_app.urls")),  # ← tus endpoints Django REST
]

# --- Archivos MEDIA (si usas uploads) ---
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# --- Servir React (todas las rutas que no sean /api o /admin) ---
urlpatterns += [
    re_path(r"^(?!api/|admin/).*", FrontendAppView.as_view(), name="frontend"),
]

# --- Archivos estáticos (solo en desarrollo o si Railway no los sirve directamente) ---
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
