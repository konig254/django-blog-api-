from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, permissions
from .models import Post
from .serializers import PostSerializer

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]  # ყველას შეუძლია ნახვა, მხოლოდ ავტორიზებულს შეუძლია შექმნა/რედაქტირება
