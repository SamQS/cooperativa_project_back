from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from django.views.static import serve
import os

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("cecomsap_app.urls")),
]

# --- Servir archivos media ---
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# --- Servir React build (index.html y archivos estáticos) ---
frontend_dir = os.path.join(settings.BASE_DIR, "frontend", "dist")

urlpatterns += [
    re_path(
        r"^(?!api/).*",
        TemplateView.as_view(
            template_name="index.html",
            extra_context={"STATIC_URL": settings.STATIC_URL},
        ),
    ),
]

# --- Servir archivos estáticos del build ---
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
