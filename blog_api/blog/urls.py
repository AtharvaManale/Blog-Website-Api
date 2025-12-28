from django.urls import path
from blog import views

urlpatterns = [
    path('home/', views.home_view),
    path('blog/<slug:slug>', views.blog_view),
]