from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from users import views

urlpatterns = [
    path('signup/', views.signup_view), ## HTTP Methods = ['POST']
    path('login/', TokenObtainPairView.as_view()), ## HTTP Methods = ['POST']
    path('login/refresh/', TokenRefreshView.as_view()), ## HTTP Methods = ['POST']
]