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
        

# My Notes:
"""
I use nested serializer because Library has a genre  field (foreignkey) and API returns just number (id)
Nested Serializer shows my the book, also shows me what is inside by using the id

Here I change the serializer, and never chagne the DB



GernreSerializer(read_only=True) -> It just shows the full genre object when sending data to Frontend. 
And I use read_only because it is just for displaying to the user.


gernre = serializers.PrimaryKeyRelatedField() -> I let the backend to save that ID in DB.
source = 'genre' -> I tell DRF, set that field to genre FK in model
write_only -> It is just used for input.

"""