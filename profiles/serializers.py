from rest_framework import serializers

from accounts.serializers import UserSerializer, UserProfileSerializer
from posts.serializers import PostSerializer
from posts.models import Post
from .models import *


class PostCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Post
        fields = ['media', 'description']



class PostAuthorGetSerializer(PostSerializer):
    owner = serializers.SerializerMethodField()

    def get_owner(self, obj):
        return obj.owner.username



class ProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    follows = serializers.SerializerMethodField()
    followers = serializers.SerializerMethodField()
    posts_count = serializers.SerializerMethodField()
    posts = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Profile
        fields = ['user', 'bio', 'avatar', 'first_name', 'last_name',
                  'follows', 'followers', 'posts_count', 'posts']
        read_only_fields = ['user', 'follows', 'followers', 
                            'posts_count', 'posts']


    def get_follows(self, obj):
        return Follow.objects.filter(user1=obj.user).count()

    def get_followers(self, obj):
        return Follow.objects.filter(user2=obj.user).count()

    def get_posts_count(self, obj):
        return Post.objects.filter(owner=obj.user).count()

    def get_posts(self, obj):
        posts = Post.objects.filter(owner=obj.user)
        return PostAuthorGetSerializer(posts, many=True).data

class LikeSaveSerializer(serializers.ModelSerializer):
    post = PostAuthorGetSerializer()
    class Meta:
        model = Save
        fields = ['post', 'created_at']


class MyFollowerSerializer(serializers.ModelSerializer):
    user1 = UserProfileSerializer()

    class Meta:
        model = Follow
        fields = ['user1', 'created_at']


class MyFollowSerializer(serializers.ModelSerializer):
    user2 = UserProfileSerializer()

    class Meta:
        model = Follow
        fields = ['user2', 'created_at']