from django.contrib import admin
from .models import Comment, Like, Post, Save

admin.site.register(Comment)
admin.site.register(Like)
admin.site.register(Post)
admin.site.register(Save)