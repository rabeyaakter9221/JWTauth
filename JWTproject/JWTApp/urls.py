from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegisterView, LoginView, stuffView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
router = DefaultRouter()
router.register(r'stuff', stuffView, basename='stuff')

urlpatterns = [
    # 1. Define the path manually using .as_view()
   path('', include(router.urls)),
    
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]