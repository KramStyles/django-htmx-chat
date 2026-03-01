from django.urls import path

from a_rtchat.views import (
    GroupChatDetailView,
    chat_index,
    GroupChatCreateView
)

urlpatterns = [
    path("", chat_index, name="chat-index"),
    path("group/<uuid:pk>/", GroupChatDetailView.as_view(), name="chats"),
    path("group/<uuid:pk>/send/", GroupChatCreateView.as_view(), name="add-chat"),

]
