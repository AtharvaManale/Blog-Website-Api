from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from comment.models import Comment
from comment.serializers import CommentListSerializer, CommentSerializer
from blog.models import Blog
from django.shortcuts import get_object_or_404
from comment.pagination import CommentPagination

@api_view(['GET'])
def comments_view(request):
    comments = Comment.objects.filter(user = request.user).order_by('created_at')
    paginator = CommentPagination()
    paginated_comments = paginator.paginate_queryset(comments, request)
    serializer = CommentListSerializer(paginated_comments, many = True)

    return paginator.get_paginated_response(serializer.data)

@api_view(['GET'])
def blogcomments_view(request, slug):
    blog = get_object_or_404(Blog, slug = slug)
    comments = Comment.objects.filter(blog = blog)
    paginator = CommentPagination()
    paginated_comments = paginator.paginate_queryset(comments, request)
    serializer = CommentListSerializer(paginated_comments, many = True)

    return paginator.get_paginated_response(serializer.data)

@api_view(['POST'])
def createComment_View(request, slug):
    blog = get_object_or_404(Blog, slug = slug)
    serializer = CommentSerializer(data = request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save(user = request.user, blog = blog)
    comment = CommentListSerializer(serializer.instance)

    return Response({"message" : "Comments has been created successfully",
                    "comment" : comment.data},
                    status = status.HTTP_201_CREATED)

@api_view(['DELETE'])
def deletecomment_view(request, id):
    comment = get_object_or_404(Comment, id = id)

    if request.user != comment.user:
        return Response({"error" : "Only the person who commented can delete"},
                        status = status.HTTP_403_FORBIDDEN)
    
    comment.delete()

    return Response({"message" : "Comment deleted successfully"},
                    status = status.HTTP_200_OK)