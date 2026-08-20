from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/services/", include("apps.services.urls")),
    path("api/chatbot/", include("apps.chatbot.urls")),
    path("api/applications/", include("apps.applications.urls")),
]
