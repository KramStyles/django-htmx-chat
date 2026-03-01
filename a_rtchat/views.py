from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, reverse
from django.views.generic import DetailView, CreateView

from a_rtchat.forms import ChatMessageCreateForm
from a_rtchat.models import ChatGroup, GroupMessage


def chat_index(request):
    return render(request, "chat/index.html")


class GroupChatDetailView(LoginRequiredMixin, DetailView):
    template_name = "chat/group_messages.html"
    queryset = ChatGroup.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["chat_messages"] = self.object.chat_messages.select_related(
            "author", "author__profile"
        ).order_by('-created_at')[:30]
        context["form"] = ChatMessageCreateForm()
        return context


class GroupChatCreateView(LoginRequiredMixin, CreateView):
    model = GroupMessage
    form_class = ChatMessageCreateForm

    def form_valid(self, form: ChatMessageCreateForm):
        pk = self.kwargs.get("pk")
        group = ChatGroup.objects.get(pk=pk)
        form.instance.author = self.request.user
        form.instance.group = group
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("chats", kwargs={"pk": str(self.kwargs.get("pk"))})

