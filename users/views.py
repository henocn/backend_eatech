from rest_framework.response import Response
from rest_framework import status
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
import random
import logging
from main.models import User
from .models import PasswordResetCode
from .serializers import (
    CustomTokenObtainPairSerializer,
    ClientRegisterSerializer,
    InternalRegisterSerializer,
    UserSerializer,
)
from main.email_utils import get_password_reset_email

logger = logging.getLogger(__name__)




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




#----------------------------------------------------------------------#
#         Vue pour la demande de réinitialisation de mot de passe      #
#----------------------------------------------------------------------#
class ForgotPasswordView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        """
        Envoie un email avec un code de réinitialisation à 6 chiffres
        
        Paramètres:
        - email: L'adresse email de l'utilisateur (requis)
        """
        email = request.data.get('email')
        
        if not email:
            return Response(
                {'error': 'L\'email est obligatoire'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            # Pour des raisons de sécurité, on ne dit pas si l'email existe ou non
            return Response(
                {'message': 'Si cet email existe dans notre système, vous recevrez un code de réinitialisation.'},
                status=status.HTTP_200_OK
            )
        
        # Générer un code à 6 chiffres
        reset_code = str(random.randint(100000, 999999))
        
        # Supprimer les anciens codes pour cet utilisateur
        PasswordResetCode.objects.filter(user=user).delete()
        
        # Créer un nouveau code valide 15 minutes
        expires_at = timezone.now() + timedelta(minutes=15)
        password_reset = PasswordResetCode.objects.create(
            user=user,
            code=reset_code,
            expires_at=expires_at
        )
        
        # Envoyer l'email
        try:
            subject, html_message = get_password_reset_email(user.email, reset_code)
            send_mail(
                subject,
                "",  # Corps texte vide
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                html_message=html_message,
                fail_silently=False,
            )
            logger.info(f"Email de réinitialisation envoyé à {user.email}")
        except Exception as e:
            logger.error(f"Erreur lors de l'envoi de l'email à {user.email}: {str(e)}")
            return Response(
                {'error': 'Erreur lors de l\'envoi de l\'email'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
        return Response(
            {'message': 'Si cet email existe dans notre système, vous recevrez un code de réinitialisation.'},
            status=status.HTTP_200_OK
        )




#----------------------------------------------------------------------#
#         Vue pour la réinitialisation de mot de passe                  #
#----------------------------------------------------------------------#
class ResetPasswordView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        """
        Réinitialise le mot de passe avec un code valide
        
        Paramètres:
        - email: L'adresse email de l'utilisateur (requis)
        - code: Le code à 6 chiffres (requis)
        - new_password: Le nouveau mot de passe (requis)
        """
        email = request.data.get('email')
        code = request.data.get('code')
        new_password = request.data.get('new_password')
        
        if not all([email, code, new_password]):
            return Response(
                {'error': 'L\'email, le code et le nouveau mot de passe sont obligatoires'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response(
                {'error': 'Utilisateur non trouvé'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        try:
            password_reset = PasswordResetCode.objects.get(user=user, code=code)
        except PasswordResetCode.DoesNotExist:
            return Response(
                {'error': 'Code invalide'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Vérifier si le code est toujours valide
        if not password_reset.is_valid():
            return Response(
                {'error': 'Code expiré ou déjà utilisé'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Réinitialiser le mot de passe
        user.set_password(new_password)
        user.save()
        
        # Marquer le code comme utilisé
        password_reset.mark_as_used()
        
        logger.info(f"Mot de passe réinitialisé pour {user.email}")
        
        return Response(
            {'message': 'Mot de passe réinitialisé avec succès. Vous pouvez maintenant vous connecter.'},
            status=status.HTTP_200_OK
        )




#----------------------------------------------------------------------#
#     Vue pour le changement de mot de passe (utilisateur authentifié) #
#----------------------------------------------------------------------#
class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        user = request.user
        old_password = request.data.get('old_password')
        new_password = request.data.get('new_password')
        
        if not all([old_password, new_password]):
            return Response(
                {'error': 'L\'ancien mot de passe et le nouveau mot de passe sont obligatoires'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Vérifier que l'ancien mot de passe est correct
        if not user.check_password(old_password):
            return Response(
                {'error': 'L\'ancien mot de passe est incorrect'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Vérifier que le nouveau mot de passe n'est pas le même que l'ancien
        if user.check_password(new_password):
            return Response(
                {'error': 'Le nouveau mot de passe doit être différent de l\'ancien'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user.set_password(new_password)
        user.save()
        
        logger.info(f"Mot de passe changé pour {user.email}")
        return Response({'message': 'Mot de passe changé avec succès'}, status=status.HTTP_200_OK)
