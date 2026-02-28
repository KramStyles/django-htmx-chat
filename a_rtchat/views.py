from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import DetailView

from a_rtchat.models import ChatGroup


def chat_index(request):
    return render(request, "chat/index.html")


class GroupChatDetailView(LoginRequiredMixin, DetailView):
    template_name = "chat/group_messages.html"
    queryset = ChatGroup.objects.all()

