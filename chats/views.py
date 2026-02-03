from django.shortcuts import get_object_or_404
from django.db.models import Q
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser

from accounts.models import CustomUser
from accounts.serializers import UserSerializer, UserProfileSerializer
from profiles.models import Profile, Follow
from .serializers import *
from .models import *

class ChatListAPIView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ChatListSerializer    

    def get_queryset(self):
        user = self.request.user
        return (
            Chat.objects
            .filter(Q(user1=user) | Q(user2=user))
            .select_related('user1', 'user2'))
    
    def get_serializer_context(self):
        return {'request': self.request}



class ChatCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                'user': openapi.Schema(
                    type=openapi.TYPE_INTEGER,
                )
            }
        ),
    )
    def post(self, request):
        user2_id = request.data.get('user')
        user1 = request.user

        user2 = get_object_or_404(CustomUser, id=user2_id)

        chat = Chat.objects.filter(
            (Q(user1=user1) & Q(user2=user2)) | (Q(user2=user1) & Q(user1=user2)))
        
        if chat:
            return Response({'detail':'this chat is already created'}, status=status.HTTP_200_OK)
        Chat.objects.create(user1=user1, user2=user2)
        return Response({'detail':'create was successfully'}, status=status.HTTP_201_CREATED)


class MessageListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    

    def get(self, request, pk):
        user = request.user
        
        chat = get_object_or_404(
            Chat,
            Q(user1=user) | Q(user2=user),
            pk=pk
        )
        messages = Message.objects.filter(chat=chat)
        serializer = MessageSerialzier(messages, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

    @swagger_auto_schema(
            request_body=MessageSerialzier
    )
    def post(self, request, pk):
        user = request.user
        chat = get_object_or_404(Chat, id=pk)
        text = request.data.get('message')
        Message.objects.create(sender=user, chat=chat, message=text)
        return Response({'detail':'success'}, status=status.HTTP_200_OK)
    


    