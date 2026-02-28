from django.urls import path

from a_rtchat.views import GroupChatDetailView, chat_index

urlpatterns = [
    path("", chat_index, name="chat-index"),
    path("group/<uuid:pk>/", GroupChatDetailView.as_view(), name="chat-index"),

]
