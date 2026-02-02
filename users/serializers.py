from rest_framework import serializers
from profiles.serializers import ProfileSerializer

class UsersProfileSerializer(ProfileSerializer):
    user = serializers.CharField(source='user.username')
    
    # class Meta:
    #     fields = ['user', 'bio', 'avatar', 'first_name', 'last_name',
    #               'follows', 'followers', 'posts_count', 'posts']
    #     read_only_fields = ['user', 'follows', 'followers', 
    #                         'posts_count', 'posts']