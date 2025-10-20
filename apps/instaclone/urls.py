from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import *

app_name = 'instaclone'

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    
    path('profile/<str:username>/', ProfileView.as_view(), name='profile'),
    path('posts/', PostListCreateView.as_view(), name='posts'),
    path('posts/<int:pk>/like/', LikePostView.as_view(), name='like-post'),
    path('posts/<int:pk>/comment/', CommentCreateView.as_view(), name='comment-post'),
    path('users/<str:username>/follow/', FollowUserView.as_view(), name='follow-user')
    
]