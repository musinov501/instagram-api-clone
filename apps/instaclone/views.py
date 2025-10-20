from rest_framework import generics, permissions
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.models import User
from .models import Profile, Post, Comment
from .serializers import *
from rest_framework.permissions import IsAuthenticated


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer



class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    
    
    def get(self, request, username):
        user = User.objects.get(username=username)
        profile = Profile.objects.get(user=user)
        serializer = ProfileSerializer(profile)
        return Response(serializer.data)
    
    
    def patch(self, request, username):
        profile = Profile.objects.get(user__username=username)
        if request.user != profile.user:
            return Response({'error': 'Not allowed'}, status = status.HTTP_403_FORBIDDEN)
        serializer = ProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_401_UNAUTHORIZED)
    

class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
        
class LikePostView(APIView):
    permission_classes = [IsAuthenticated]
    
    
    def post(self, request, pk):
        post = Post.objects.get(pk=pk)
        if request.user in post.likes.all():
            post.likes.remove(request.user)
            return Response({'message': 'Unliked'})
        post.likes.add(request.user)
        return Response({'message': 'Liked'})
    

class CommentCreateView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request, pk):
        post = Post.objects.get(pk=pk)
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author=request.user, post=post)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class FollowUserView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request, username):
        user_to_follow = User.objects.get(username=username)
        profile = Profile.objects.get(user=user_to_follow)
        
        
        if request.user in profile.followers.all():
            profile.followers.remove(request.user)
            return Response({'message': 'Unfollowed'})
        profile.followers.add(request.user)
        return Response({'message': 'Followed'})
    
    
