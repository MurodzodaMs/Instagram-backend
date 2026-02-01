from rest_framework import serializers

from accounts.serializers import UserProfileSerializer
from .models import *


class PostSerializer(serializers.ModelSerializer):
    likes = serializers.SerializerMethodField()
    comments = serializers.SerializerMethodField()
    saves = serializers.SerializerMethodField()
    owner = UserProfileSerializer(read_only=True)

    class Meta:
        model = Post
        fields = [
            'id', 'owner', 'media', 'created_at', 
            'description', 'likes', 'comments', 'saves',
        ]
        read_only_fields = ['owner', 'likes', 'comments', 'saves', 'created_at']

    def get_likes(self, obj):
        return Like.objects.filter(post=obj).count()
    
    def get_comments(self, obj):
        return Comment.objects.filter(post=obj).count()
    
    def get_saves(self, obj):
        return Save.objects.filter(post=obj).count()
    


class LikeListSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username')
    
    class Meta:
        model = Like
        fields = ['username', 'created_at']


class LikeCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Like
        fields = ['user', 'post', 'created_at']
        read_only_fields = ['user', 'created_at']



class CommentListSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username')

    class Meta:
        model = Comment
        fields = ['id', 'username', 'comment', 'created_at']



class CommentCreateSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(
        default=serializers.CurrentUserDefault()
    )

    class Meta:
        model = Comment
        fields = ['id', 'user', 'post', 'comment', 'created_at']
        read_only_fields = ['id', 'created_at']


class SaveCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Save
        fields = ['user', 'post', 'created_at']
        read_only_fields = ['user', 'created_at']

