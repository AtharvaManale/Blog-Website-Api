from django.urls import path
from blog import views

urlpatterns = [
    path('home/', views.home_view),
    path('blog/<slug:slug>', views.blog_view),
    path('ownedblogs/', views.ownedblog_view),
    path('createblog/', views.createblog_view),
    path('updateblog/<slug:slug>/', views.updateblog_view),
    path('deleteblog/<slug:slug>/', views.deleteblog_view),
]