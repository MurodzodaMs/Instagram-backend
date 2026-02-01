from django.urls import path
from .views import *

urlpatterns = [
    path('', PostListAPIView.as_view()),  # all posts
    path('<int:pk>/', PostRetrieveAPIView.as_view()),  # one post
    path('<int:pk>/like/', LikeListAPIView.as_view()), # list users who liked this post
    path('<int:pk>/like/act/', LikeCreateAPIView.as_view()), # create/delete like
    path('<int:pk>/comment/', CommentListCreateAPIView.as_view()), # list/create comments
    path('<int:pk>/comment/<int:com_id>/act/', CommentDestroyAPIView.as_view()), # delete comment
    path('<int:pk>/save/act/', SaveCreateAPIView.as_view()), # create/delete save 
] 