from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import BlogListSerializer, BlogSerializer, CreateBlogSerializer
from blog.models import Blog
from comment.models import Comment
from comment.serializers import CommentListSerializer
from django.shortcuts import get_object_or_404
from blog.pagination import BlogPagination, CommentPagination

@api_view(['GET'])
def home_view(request):
    blogs = Blog.objects.all().order_by('created_at')
    paginator = BlogPagination()
    paginated_blogs = paginator.paginate_queryset(blogs, request)
    serialzer = BlogListSerializer(paginated_blogs, many = True)

    return paginator.get_paginated_response(serialzer.data)

@api_view(['GET'])
def blog_view(request, slug):
    blog = get_object_or_404(Blog, slug = slug)
    serializer = BlogSerializer(blog)
    comments = Comment.objects.filter(blog = blog).order_by('created_at')
    paginator = CommentPagination()
    paginated_comments = paginator.paginate_queryset(comments, request)
    comments_serializer = CommentListSerializer(paginated_comments, many = True)

    return Response({"blog" : serializer.data,
                    "comments" : paginator.get_paginated_response(comments_serializer.data)})

@api_view(['GET'])
def ownedblog_view(request):
    blogs = Blog.objects.filter(author_id = request.user).order_by('created_at')
    paginator = BlogPagination()
    paginated_blogs = paginator.paginate_queryset(blogs, request)
    serializer = BlogListSerializer(paginated_blogs, many = True)

    return paginator.get_paginated_response(serializer.data)

@api_view(['POST'])
def createblog_view(request):
    serializer = CreateBlogSerializer(data = request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save(author = request.user)

    return Response({'message':'Created Blog Successfully',
                     'blog': serializer.data},
                    status = status.HTTP_201_CREATED)

@api_view(['PUT', 'PATCH'])
def updateblog_view(request, slug):
    blog = get_object_or_404(Blog, slug = slug)

    if blog.author != request.user:
        return Response({"error": "Only author of the blog can make changes"},
                        status = status.HTTP_403_FORBIDDEN)

    serializer = CreateBlogSerializer(blog, data = request.data, partial = True)
    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response({'message': 'Blog Updated Successfully',
                     'blog' : serializer.data},
                     status = status.HTTP_202_ACCEPTED)

@api_view(['DELETE'])
def deleteblog_view(request, slug):
    blog = get_object_or_404(Blog, slug = slug)

    if blog.author != request.user:
        return Response({"error": "Only author of the blog can make changes"},
                        status = status.HTTP_403_FORBIDDEN)
    
    blog.delete()

    return Response({'message': 'Blog is deleted successfully'},
                    status = status.HTTP_204_NO_CONTENT)