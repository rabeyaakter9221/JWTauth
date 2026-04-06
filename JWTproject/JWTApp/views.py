from rest_framework import generics,status
from rest_framework.response import Response
from .serializers import registerSerializer
from .serializers import LoginSerializer
from .serializers import stuffSerializer
from .models import stuffModel
from rest_framework_simplejwt.tokens import RefreshToken # type: ignore
class RegisterView(generics.CreateAPIView):
    serializer_class = registerSerializer
    permission_classes = []

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
			        "success": True,
							"message": "User registered successfully"
		        },
            status=status.HTTP_201_CREATED
        )
class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = []

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)

        return Response({
            "success": True,
            "message": "Login successful",
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "data": {
                "username": user.username,
                "email": user.email,
                "user_type": user.user_type
            }
        }, status=status.HTTP_200_OK)
        
from rest_framework import viewsets # Import viewsets

class stuffView(viewsets.ModelViewSet): # Change inheritance
    serializer_class = stuffSerializer
    queryset = stuffModel.objects.all()
        
# Create your views here.
