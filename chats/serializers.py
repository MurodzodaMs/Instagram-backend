from rest_framework import serializers 
from .models import *

class ChatListSerializer(serializers.ModelSerializer):
    companion = serializers.SerializerMethodField()

    class Meta:
        model = Chat
        fields = ['id', 'title', 'companion', 'created_at']

    def get_companion(self, obj):
        if obj.user1 == self.context['request'].user:
            return obj.user2.username
        return obj.user1.username
    
class MessageSerialzier(serializers.ModelSerializer):
    user = serializers.CharField(source='sender.username', read_only=True)

    class Meta:
        model = Message
        fields = ['user', 'message', 'created_at']
        read_only_fields = ['user', 'created_at']

