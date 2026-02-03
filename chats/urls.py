from django.urls import path
from .views import *

urlpatterns = [
    path('', ChatListAPIView.as_view()), # list our chats
    path('create/', ChatCreateAPIView.as_view()), # create chat
    path('<int:pk>/', MessageListCreateAPIView.as_view()) # get list and create message
]
