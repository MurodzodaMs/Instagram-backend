from django.urls import path
from .views import *

urlpatterns = [
    path('', ProfileReadAPIView.as_view()), # read update profile
    path('post/', PostCreateAPIView.as_view()), # create post
    path('my_save/', MySaveListAPIView.as_view()), # list save_posts
    path('my_like/', MyLikeListAPIView.as_view()), # list like_posts
    path('my_follows/', max), # list podpiski
    path('my_followers/', max), # list podpischiki 
]
