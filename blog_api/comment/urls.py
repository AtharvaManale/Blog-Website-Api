from django.urls import path
from comment import views

urlpatterns = [
    path('comments/', views.comments_view),
    path('blog/<slug:slug>/comment/', views.createComment_View),
    path('comment/<int:id>/', views.deletecomment_view),
]