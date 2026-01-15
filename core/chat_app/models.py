from django.db import models
import uuid

# Create your models here.


class ChatSession(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def messages(self):
        return self.messages.all()


class Message(models.Model):
    chat_session = models.ForeignKey(
        ChatSession, related_name="messages", on_delete=models.CASCADE
    )
    sender = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
