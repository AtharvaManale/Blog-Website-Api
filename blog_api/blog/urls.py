from django.urls import path
from blog import views

urlpatterns = [
    path('home/', views.home_view), ## HTTP Methods = ['GET']
    path('ownedblogs/', views.ownedblog_view), ## HTTP Methods = ['GET']
    path('create/', views.createblog_view), ## HTTP Methods = ['POST']
    path('<slug:slug>/', views.blog_view), ## HTTP Methods = ['GET']
    path('<slug:slug>/', views.updateblog_view), ## HTTP Methods = ['PUT', 'PATCH']
    path('<slug:slug>/', views.deleteblog_view), ## HTTP Methods = ['DELETE']
]