from django.shortcuts import get_object_or_404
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



class SearchUserAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                'username': openapi.Schema(type=openapi.TYPE_STRING)
            }
        ),
        # responses={200: UserSerializer(many=True)}
    )
    def post(self, request):
        username = request.data.get('username')
        if not username:
            return Response({'detail':'field does not be empty'}, status=status.HTTP_400_BAD_REQUEST)
        users = CustomUser.objects.filter(username__icontains=username)
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



class UserReadAPIView(generics.RetrieveAPIView):
    queryset = CustomUser.objects.all()
    permission_classes = [IsAuthenticated]
    serializer_class = UsersProfileSerializer
    # parser_classes = [MultiPartParser, FormParser]

    def get_object(self):
        user = self.kwargs.get('pk')
        obj = get_object_or_404(Profile, user__id=user)
        return obj
    
class FollowCreateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        user2 = CustomUser.objects.filter(id=pk).first()
        user1 = request.user
        foll = Follow.objects.filter(user1=user1, user2=user2).first()
        if foll:
            foll.delete()
            return Response({'detail': 'follow was deleted'}, status=status.HTTP_204_NO_CONTENT)
        Follow.objects.create(user1=user1, user2=user2)
        return Response({'detail':'you follow'}, status=status.HTTP_200_OK)
