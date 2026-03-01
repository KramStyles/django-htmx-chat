from django import forms

from a_rtchat.models import ChatGroup, GroupMessage


class ChatMessageCreateForm(forms.ModelForm):
    class Meta:
        model = GroupMessage
        fields = ["body"]
        widgets = {
            # "body":
        }
