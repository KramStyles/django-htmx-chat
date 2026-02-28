from django.db import models
from django.contrib.auth.models import User

from a_core.models import BaseModel


class ChatGroup(BaseModel):
    group_name = models.CharField(max_length=128, unique=True)

    def __str__(self):
        return self.group_name


class GroupMessage(BaseModel):
    group = models.ForeignKey(
        ChatGroup,
        related_name="chat_messages",
        on_delete=models.CASCADE
    )
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    body = models.TextField()

    def __str__(self):
        excerpt = "..." if len(self.body) > 25 else ""
        return f"{self.author.username} : {self.body[:25]}{excerpt}"

    class Meta:
        ordering = ["-created_at"]
