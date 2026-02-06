from rest_framework.response import Response
from rest_framework import status
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework_simplejwt.tokens import RefreshToken
from main.models import User
from .serializers import (
    CustomTokenObtainPairSerializer,
    ClientRegisterSerializer,
    InternalRegisterSerializer,
    UserSerializer,
)




#----------------------------------------------------------------------#
#        Vue personnalisée pour l'obtention des tokens JWT             #
#----------------------------------------------------------------------#
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer





#----------------------------------------------------------------------#
#      Vue pour l'enregistrement des utilisateurs clients              #
#----------------------------------------------------------------------#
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





#----------------------------------------------------------------------#
#       Vue pour l'enregistrement des utilisateurs internes            #
#----------------------------------------------------------------------#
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





#----------------------------------------------------------------------#
#     Pour le READ DETAILS, UPDATE CHANGE PASSWORD ET DELETE           #
#----------------------------------------------------------------------#
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request):
        user = request.user
        serializer = UserSerializer(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request):
        user = request.user
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)