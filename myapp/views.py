from django.shortcuts import render
from .serializers import LibrarySerializer
from .models import Library
from rest_framework import generics
from rest_framework import permissions
from rest_framework import filters
from rest_framework import status
from rest_framework.response import Response
from .permissions import IsOwner



class BookCreateView(generics.CreateAPIView):
    queryset = Library.objects.all()
    serializer_class = LibrarySerializer
    permission_classes = [permissions.IsAuthenticated]

    # User is required and I set it. I inject logic before saving. DRF validates request data
    def perform_create(self, serializer):
        serializer.save(user= self.request.user)


class BookListView(generics.ListAPIView):
    queryset = Library.objects.all()
    serializer_class = LibrarySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'author', 'description', 'published_year'] # I search by these fields
    ordering_fields = ['-created_at'] # I order by created_at field. I use ordering to avoid random data



class UpdateBookView(generics.UpdateAPIView):
    serializer_class = LibrarySerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    


class DeleteBookView(generics.DestroyAPIView):
    serializer_class = LibrarySerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    
