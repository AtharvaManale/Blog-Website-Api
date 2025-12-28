from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import HomeBlogSerializer, BlogSerializer
from blog.models import Blog
from django.shortcuts import get_object_or_404

api_view(['GET'])
def home_view(request):
    blogs = Blog.objects.all().order_by('created_at')
    serialzer = HomeBlogSerializer(blogs, many = True)

    return Response(serialzer.data)

api_view(['GET'])
def blog_view(request, slug):
    blog = get_object_or_404(Blog, slug = slug)
    serializer = BlogSerializer(blog)

    return Response(serializer.data)