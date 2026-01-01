from rest_framework import serializers
from blog.models import Blog

class BlogListSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Blog
        fields  = ['id', 'title', 'tag', 'created_at', 'author', 'slug']
    
class BlogSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Blog
        fields = ['id', 'title', 'tag', 'created_at', 'author', 'content']

class CreateBlogSerializer(serializers.ModelSerializer):

    class Meta:
        model = Blog
        fields = ['title', 'tag', 'content']
