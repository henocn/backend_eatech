from urllib import request
from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from django.db.models import Sum, Count, Q
import logging
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.views import APIView
from rest_framework import viewsets, status
from main.models import Cart, Media, Payment, PhotographySession, Studio, PhotographySet
from main.serializers import (
    CartSerializer,
    MediaSerializer,
    PaymentSerializer,
    StudioSerializer,
    PhotographySetSerializer,
    PhotographySetSerializerCust,
    PhotographySetListSerializer,
    PhotographySetDetailSerializer,
    PhotographySessionSerializer,
)
from main.email_utils import get_cart_confirmation_email
from users.models import User, Client, InternalUser

logger = logging.getLogger(__name__)




#----------------------------------------------------------------------#
#           Vue pour la gestion des médias photographiques             #
#----------------------------------------------------------------------#
class MediaViewSet(viewsets.ModelViewSet):
    queryset = Media.objects.all()
    serializer_class = MediaSerializer
    # permission_classes = [IsAuthenticated]
    
    
    
    
    
#----------------------------------------------------------------------#
#        Vue pour la gestion du studio photographique                  #
#----------------------------------------------------------------------#
class StudioViewSet(viewsets.ModelViewSet):
    queryset = Studio.objects.all()
    serializer_class = StudioSerializer
    # permission_classes = [IsAuthenticated]

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    

    @action(detail=True, methods=['get'])
    def decos(self, request, pk=None):
        studio = self.get_object()
        decos = PhotographySet.objects.filter(studio=studio)
        serializer = PhotographySetSerializerCust(decos, many=True, context=self.get_serializer_context())
        return Response(serializer.data)
    




#----------------------------------------------------------------------#
#         Vue pour la gestion du décos photographique                  #
#----------------------------------------------------------------------#
class PhotographySetViewSet(viewsets.ModelViewSet):
    queryset = PhotographySet.objects.all()
    serializer_class = PhotographySetSerializerCust

    def get_serializer_class(self):
        if self.action == "list":
            return PhotographySetListSerializer
        if self.action == "retrieve":
            return PhotographySetDetailSerializer
        return PhotographySetSerializerCust

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [AllowAny()]
        return [IsAuthenticated()]

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    
    
    
#----------------------------------------------------------------------#
#                    POur le crud des sessions photos                  #
#----------------------------------------------------------------------#
class PhotographySessionViewSet(viewsets.ModelViewSet):
    queryset = PhotographySession.objects.all()
    serializer_class = PhotographySessionSerializer
    # permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = PhotographySession.objects.all()
        user_id = self.request.query_params.get('user', None)
        if user_id is not None:
            queryset = queryset.filter(client__user_id=user_id)
        return queryset




#----------------------------------------------------------------------#
#                    Pour le crud des paniers                          #
#----------------------------------------------------------------------#
class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer
    # permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # queryset = Cart.objects.all()
        queryset = Cart.objects.filter(photography_sessions__isnull=False).distinct()
        user_id = self.request.query_params.get('user', None)
        if user_id is not None:
            queryset = queryset.filter(client__user_id=user_id)
        return queryset

    @action(detail=True, methods=['post'])
    def add_session(self, request, pk=None):
        cart = self.get_object()
        session_id = request.data.get('session_id')

        try:
            session = PhotographySession.objects.get(id=session_id)
            if cart.add_session(session):
                serializer = self.get_serializer(cart)
                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                return Response({'error': 'Impossible d\'ajouter la session'}, status=status.HTTP_400_BAD_REQUEST)
        except PhotographySession.DoesNotExist:
            return Response({'error': 'Session non trouvée'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=True, methods=['post'])
    def remove_session(self, request, pk=None):
        cart = self.get_object()
        session_id = request.data.get('session_id')

        try:
            session = PhotographySession.objects.get(id=session_id)
            cart.remove_session(session)
            serializer = self.get_serializer(cart)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except PhotographySession.DoesNotExist:
            return Response({'error': 'Session non trouvée'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=True, methods=['post'])
    def clear_cart(self, request, pk=None):
        cart = self.get_object()
        cart.clear_cart()
        serializer = self.get_serializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def confirm_cart(self, request, pk=None):
        cart = self.get_object()
        cart.photography_sessions.all().update(status='confirmed')
        
        # Envoyer un email au client
        client = cart.client
        user_email = client.user.email
        client_name = client.user.first_name or client.user.username
        
        # Récupérer le sujet et le message HTML formaté
        subject, html_message = get_cart_confirmation_email(client_name, cart.id)
        
        email_status = 'success'
        email_error = None
        
        try:
            logger.info(f"Tentative d'envoi d'email à {user_email} pour le panier {cart.id}")
            result = send_mail(
                subject,
                "",  # Corps texte vide
                settings.DEFAULT_FROM_EMAIL,
                [user_email],
                html_message=html_message,
                fail_silently=False,
            )
            logger.info(f"Email envoyé avec succès au client {client_name} ({user_email}) - {result} message(s) envoyé(s)")
            print(f"Email envoyé avec succès à {user_email}")
        except Exception as e:
            email_status = 'failed'
            email_error = str(e)
            logger.error(f"Erreur lors de l'envoi de l'email à {user_email}: {email_error}")
            print(f"Erreur lors de l'envoi de l'email: {email_error}")
        
        serializer = self.get_serializer(cart)
        response_data = serializer.data
        response_data['email_status'] = email_status
        if email_error:
            response_data['email_error'] = email_error
        
        return Response(response_data, status=status.HTTP_200_OK)




#----------------------------------------------------------------------#
#                    Pour le crud des paiements                        #
#----------------------------------------------------------------------#
class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    # permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Payment.objects.all()
        user_id = self.request.query_params.get('user', None)
        if user_id is not None:
            queryset = queryset.filter(cart__client__user_id=user_id)
        return queryset

    @action(detail=True, methods=['post'])
    def process_payment(self, request, pk=None):
        payment = self.get_object()

        if payment.status == 'pending':
            payment.status = 'completed'
            payment.payment_date = request.data.get('payment_date')
            payment.save()

            payment.cart.status = 'paid'
            payment.cart.save()

            serializer = self.get_serializer(payment)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Paiement déjà traité'}, status=status.HTTP_400_BAD_REQUEST)




class StatsView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        users_total = User.objects.count()
        clients_total = Client.objects.count()
        internal_users_total = InternalUser.objects.count()
        
        sessions_total = PhotographySession.objects.count()
        sessions_pending = PhotographySession.objects.filter(status='pending').count()
        sessions_confirmed = PhotographySession.objects.filter(status='confirmed').count()
        sessions_completed = PhotographySession.objects.filter(status='completed').count()
        sessions_cancelled = PhotographySession.objects.filter(status='cancelled').count()
        
        carts_total = Cart.objects.count()
        
        payments_total = Payment.objects.count()
        payments_pending = Payment.objects.filter(status='pending').count()
        payments_completed = Payment.objects.filter(status='completed').count()
        payments_failed = Payment.objects.filter(status='failed').count()
        payments_revenue = Payment.objects.filter(status='completed').aggregate(total=Sum('amount'))['total'] or 0
        
        studios_total = Studio.objects.count()
        decos_total = PhotographySet.objects.count()
        medias_total = Media.objects.count()
        
        return Response({
            'users': {
                'total': users_total,
                'clients': clients_total,
                'internal': internal_users_total
            },
            'sessions': {
                'total': sessions_total,
                'pending': sessions_pending,
                'confirmed': sessions_confirmed,
                'completed': sessions_completed,
                'cancelled': sessions_cancelled
            },
            'carts': {
                'total': carts_total
            },
            'payments': {
                'total': payments_total,
                'pending': payments_pending,
                'completed': payments_completed,
                'failed': payments_failed,
                'revenue': payments_revenue
            },
            'studio': {
                'studios': studios_total,
                'decos': decos_total,
                'medias': medias_total
            }
        }, status=status.HTTP_200_OK)

