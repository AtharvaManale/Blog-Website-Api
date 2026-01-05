from rest_framework import pagination

class BlogPagination(pagination.LimitOffsetPagination):
    default_limit = 5
    max_limit = 10


class CommentPagination(pagination.PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 15