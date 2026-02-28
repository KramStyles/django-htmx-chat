from django.urls import path

from a_rtchat.views import chat_index

urlpatterns = [
    path("", chat_index, name="chat-home")
]
