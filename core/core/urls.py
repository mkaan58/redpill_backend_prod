# core/urls.py
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('accounts/', include('allauth.urls')),
    path('admin/', admin.site.urls),
    path('api/users/', include('users.api.urls')),
    path('api/payments/',include('payments.urls')),
    path('api/chatbot/', include('chatbot.api.urls')),
]

