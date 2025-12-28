from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Blog(models.Model):
    tag_choices = [
        ('Educational', 'Educational'),
        ('Tech','Tech'),
        ('Philosophy', 'Philosophy'),
        ('Medical', 'Medical'),
        ('Economy', 'Economy'),
        ('History', 'History'),
        ('Politics', 'Politics'),
        ('Health', 'Health'),
        ('Food', 'Food'),
        ('Travel', 'Travel'),
        ('Coding', 'Coding'),
        ('Experience', 'Experience'),
        ('Sports', 'Sports'),
    ]
    id = models.BigAutoField(primary_key = True)
    author_id = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "blogs")
    title = models.CharField(max_length = 200)
    slug = models.SlugField()
    content = models.TextField(blank = False)
    created_at = models.DateField(auto_now_add = True)
    tag = models.CharField(max_length=20, choices = tag_choices)
    liked_by = models.ManyToManyField(User, related_name="Likes")

    def save(self, *args, **kwargs):
        if not self.pk:
            super().save(*args, **kwargs)

        if not self.slug:
            self.slug = slugify(f"{self.title}-{self.pk}")
            super().save(update_fields=['slug'])

    def __str__(self):
        return self.title

class Comments(models.Model):
    id = models.BigAutoField(primary_key = True)
    blog_id = models.ForeignKey(Blog, on_delete =models.CASCADE, related_name = "comments")
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, related_name = "comments")
    content = models.TextField(blank = False)
    created_at = models.DateField(auto_now_add = True)

    def __str__(self):
        return f"Comment by {self.user_id.username} on {self.blog_id.slug} blog"
