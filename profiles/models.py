from django.db import models
from accounts.models import CustomUser
from posts.models import Save, Comment, Like, Post

class Profile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    bio = models.TextField(null=True, blank=True)
    avatar = models.ImageField(null=True, blank=True) # upload_to=''
    first_name = models.CharField(max_length=50, null=True, blank=True)
    last_name = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self) -> str:
        return self.user.username + ' profile'


class Follow(models.Model):
    user1 = models.ForeignKey(CustomUser, 
        on_delete=models.CASCADE, related_name='podpiski')
    user2 = models.ForeignKey(CustomUser, 
        on_delete=models.CASCADE, related_name='podpischiki')
    created_at = models.DateTimeField(auto_now_add=True)