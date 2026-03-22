from django.urls import path
from .views import whatsapp_dashboard

urlpatterns = [
    # path('', send_message_view, name='send_message'),
    path('', whatsapp_dashboard, name='process_messages'),
]