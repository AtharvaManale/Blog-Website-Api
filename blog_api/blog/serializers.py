from rest_framework import serializers
from blog.models import Blog


class HomeBlogSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author_id.username', read_only=True)

    class Meta:
        model = Blog
        fields  = ['id', 'title', 'tag', 'created_at', 'author']
    
class BlogSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author_id.username', read_only=True)

    class Meta:
        model = Blog
        fields = ['id', 'title', 'tag', 'created_at', 'author', 'content']