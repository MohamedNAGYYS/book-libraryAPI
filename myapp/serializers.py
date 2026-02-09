from rest_framework import serializers
from .models import Library
from .models import Genre


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name']

class LibrarySerializer(serializers.ModelSerializer):
    
    genre = GenreSerializer(read_only=True) # For Frontend, Frontend wants genre name, not id. So here for Frontend (Read Only)

    genre_id = serializers.PrimaryKeyRelatedField( # Backend wants id to save in DB. Here for Backend (Write only)
        source = 'genre',
        queryset = Genre.objects.all(),
        write_only = True
    )
    
    
    class Meta:
        model = Library
        fields = ['id', 'title', 'description', 'author', 'published_year', 'genre', 'genre_id', 'created_at', 'updated_at']
        read_only_fields  = ['created_at', 'updated_at']
        
