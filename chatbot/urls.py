from django.urls import path
from . import views

urlpatterns = [
    path('api/', views.chat_view, name='chat_api'),
]
