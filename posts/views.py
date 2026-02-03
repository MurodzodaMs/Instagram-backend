from rest_framework.views import APIView
from rest_framework import status, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser

from .models import *
from .serializers import *
from .permissions import *


class PostListAPIView(generics.ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    queryset = Post.objects.filter(owner__is_private=False, is_deleted=False)


class PostRetrieveAPIView(generics.RetrieveAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]
    queryset = Post.objects.filter(owner__is_private=False, is_deleted=False)


class LikeListAPIView(generics.ListAPIView):
    serializer_class = LikeListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Like.objects.filter(post__id=self.kwargs['pk']).select_related('user')
    


class LikeCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request, pk):
        user = request.user
        post = Post.objects.filter(id=pk).first()
        
        if not post:
            return Response({'detail':'not found this post'}, status=status.HTTP_400_BAD_REQUEST)
        like = Like.objects.filter(post=post, user=user).first()
        if like:
            like.delete()
            return Response({'detail':'like deleted'}, status=status.HTTP_204_NO_CONTENT)            
        serializer = LikeCreateSerializer(
            data={'post': post.id}  # type: ignore
        )        
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SaveCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        user = request.user
        post = Post.objects.filter(id=pk).first()
        
        if not post:
            return Response({'detail':'not found this post'}, status=status.HTTP_400_BAD_REQUEST)
        save = Save.objects.filter(post=post, user=user).first()
        if save:
            save.delete()
            return Response({'detail':'like deleted'}, status=status.HTTP_204_NO_CONTENT)            
        serializer = SaveCreateSerializer(
            data={'post': post.id}  # type: ignore
        )        
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CommentListCreateAPIView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]


    def get_queryset(self):
        return Comment.objects.filter(post__id=self.kwargs['pk']).select_related('user')
    
    def get_serializer(self, *args, **kwargs):
        if self.request.method == 'POST':
            return CommentCreateSerializer()
        elif self.request.method == 'GET':
            return CommentListSerializer()
        
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = CommentListSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
    def post(self, request, *args, **kwargs):
        user = request.user
        post = Post.objects.filter(id=kwargs['pk']).first()
        
        if not post:
            return Response({'detail':'not found this post'}, status=status.HTTP_400_BAD_REQUEST)
    
        
        serializer = CommentCreateSerializer(
            data=request.data,
            context={'request':request}
        )        
        if serializer.is_valid():
            serializer.save(post=post)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        


class CommentDestroyAPIView(APIView):
    permission_classes = [IsAuthenticated, IsOwnerComment]
    
    def delete(self, request, pk, com_id):
        comment = Comment.objects.filter(id=com_id).first()
        if not comment:
            return Response({'detail':'not found'}, 
                            status=status.HTTP_404_NOT_FOUND)
        comment.delete()
        return Response({'detail':'comment deleted'}, 
                        status=status.HTTP_204_NO_CONTENT)

