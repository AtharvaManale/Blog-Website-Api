from rest_framework import serializers
from comment.models import Comment

class CommentListSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source = 'user.username', read_only = True)
    blog = serializers.CharField(source = 'blog.slug', read_only = True)

    class Meta:
        model = Comment
        fields = ["id", "user", "blog", "content", "created_at"]
    
class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields  = ["content"]