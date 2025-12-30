from django.db import models
from django.contrib.auth.models import User
from blog.models import Blog

class Comment(models.Model):
    id = models.BigAutoField(primary_key = True)
    blog = models.ForeignKey(Blog, on_delete =models.CASCADE, related_name = "comments")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name = "comments")
    content = models.TextField(blank = False)
    created_at = models.DateField(auto_now_add = True)

    def __str__(self):
        return f"Comment by {self.user_id.username} on {self.blog_id.slug} blog"