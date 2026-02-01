from django.db import models
from accounts.models import CustomUser

class Chat(models.Model):
    title = models.CharField(max_length=70, null=True)
    user1 = models.ForeignKey(CustomUser , on_delete=models.CASCADE, related_name='user_chats1')
    user2 = models.ForeignKey(CustomUser , on_delete=models.CASCADE, related_name='user_chats2')
    created_at = models.DateField(auto_now_add=True)

class Message(models.Model):
    sender = models.ForeignKey(CustomUser , on_delete=models.CASCADE, related_name='user_message')
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE, related_name='chat_message')
    created_at = models.DateTimeField(auto_now_add=False)
    message = models.TextField()
