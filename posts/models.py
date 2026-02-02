from django.db import models
from accounts.models import CustomUser

class Post(models.Model):
    owner = models.ForeignKey(CustomUser, 
        on_delete=models.CASCADE, related_name='posts'
    )
    media = models.FileField(upload_to='posts/')
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now=True)
    is_deleted = models.BooleanField(default=False)
 

class Save(models.Model):
    user = models.ForeignKey(CustomUser, 
        on_delete=models.CASCADE, related_name='user_saves')
    post = models.ForeignKey(Post, 
        on_delete=models.CASCADE, related_name='saves_posts')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.user.username + ' ' + str(self.post.id)  # type: ignore

class Like(models.Model):
    user = models.ForeignKey(CustomUser, 
        on_delete=models.CASCADE, related_name='user_likes')
    post = models.ForeignKey(Post, 
        on_delete=models.CASCADE, related_name='likes_posts')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.user.username + ' ' + str(self.post.id)  # type: ignore


class Comment(models.Model):
    user = models.ForeignKey(CustomUser, 
        on_delete=models.CASCADE, related_name='user_comments')
    post = models.ForeignKey(Post, 
        on_delete=models.CASCADE, related_name='comments_posts')
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

