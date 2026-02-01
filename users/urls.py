from django.urls import path


urlpatterns = [
    path('', max), # list users
    path('user/profile/', max), # read user profile
    path('user/profile/act/', max) # create/delete follow
]
