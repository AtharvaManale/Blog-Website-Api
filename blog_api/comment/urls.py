from django.urls import path
from comment import views

urlpatterns = [
    path('', views.comments_view), ## HTTP Methods = ['GET']
    path('<slug:slug>/comments/', views.blogcomments_view), ## HTTP Methods = ['GET']
    path('<slug:slug>/', views.createComment_View), ## HTTP Methods = ['POST']
    path('comment/<int:id>/', views.deletecomment_view), ## HTTP Methods = ['DELETE']
]