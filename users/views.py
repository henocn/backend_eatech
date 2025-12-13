from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView

from .serializers import (
    CustomTokenObtainPairSerializer,
    ClientRegisterSerializer,
    InternalRegisterSerializer,
    UserSerializer,
)


try:
    from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
    from rest_framework_simplejwt.tokens import RefreshToken

    class CustomTokenObtainPairView(TokenObtainPairView):
        serializer_class = CustomTokenObtainPairSerializer

except Exception:
    # Fallback minimal implementations if SimpleJWT not present
    class CustomTokenObtainPairView(APIView):
        def post(self, request):
            return Response({'detail': 'JWT not configured.'}, status=501)

    class TokenRefreshView(APIView):
        def post(self, request):
            return Response({'detail': 'JWT not configured.'}, status=501)


class ClientRegisterView(APIView):
    def post(self, request):
        serializer = ClientRegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()
        user = result['user']
        profile = result['profile']

        data = {'user': UserSerializer(user).data, 'profile': {'id': profile.id, 'phone': profile.phone, 'address': profile.address}}

        try:
            refresh = RefreshToken.for_user(user)
            data['tokens'] = {'refresh': str(refresh), 'access': str(refresh.access_token)}
        except Exception:
            pass

        return Response(data, status=status.HTTP_201_CREATED)


class InternalRegisterView(APIView):
    def post(self, request):
        serializer = InternalRegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()
        user = result['user']
        profile = result['profile']

        data = {'user': UserSerializer(user).data, 'profile': {'id': profile.id, 'role': profile.role, 'can_login': profile.can_login, 'speciality': profile.speciality}}

        try:
            refresh = RefreshToken.for_user(user)
            data['tokens'] = {'refresh': str(refresh), 'access': str(refresh.access_token)}
        except Exception:
            pass

        return Response(data, status=status.HTTP_201_CREATED)
