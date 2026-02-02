from rest_framework.views import APIView
from rest_framework import status, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from drf_yasg.utils import swagger_auto_schema

from .models import *
from .serializers import *


class ProfileReadAPIView(generics.RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ProfileSerializer
    parser_classes = [MultiPartParser, FormParser]

    def get_object(self):
        user = self.request.user
        obj = Profile.objects.filter(user=user).first()
        return obj


class PostCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    @swagger_auto_schema(
        request_body=PostCreateSerializer
    )
    def post(self, request):
        owner = request.user
        serializer = PostCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(owner=owner)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MySaveListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = Save.objects.filter(user=request.user).select_related('post')
        serializer = LikeSaveSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class MyLikeListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = Like.objects.filter(user=request.user).select_related('post')
        serializer = LikeSaveSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class MyFollowersListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = Follow.objects.filter(user2=request.user).select_related('user1')
        serializer = MyFollowerSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class MyFollowsListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = Follow.objects.filter(user1=request.user).select_related('user2')
        serializer = MyFollowSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


