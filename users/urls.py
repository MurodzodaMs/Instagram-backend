from django.urls import path
from .views import *

urlpatterns = [
    path('', SearchUserAPIView.as_view()), # list users
    path('<int:pk>/profile/', UserReadAPIView.as_view()), # read user profile
    path('<int:pk>/profile/act/', FollowCreateDeleteAPIView.as_view()) # create/delete follow
]
