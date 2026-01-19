from urllib import request
from django.shortcuts import render
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import viewsets, status
from main.models import Cart, DefaultWeeklyAvailability, Media, Payment, PhotographySession, Studio, PhotographySet, Period
from main.serializers import CartSerializer, DefaultWeeklyAvailabilitySerializer, MediaSerializer, PaymentSerializer, StudioSerializer, PhotographySetSerializer, PhotographySetSerializerCust, PeriodSerializer, PhotographySessionSerializer




#----------------------------------------------------------------------#
#           Vue pour la gestion des médias photographiques             #
#----------------------------------------------------------------------#
class MediaViewSet(viewsets.ModelViewSet):
    queryset = Media.objects.all()
    serializer_class = MediaSerializer
    permission_classes = [AllowAny]
    
    
    
    
    
#----------------------------------------------------------------------#
#        Vue pour la gestion du studio photographique                  #
#----------------------------------------------------------------------#
class StudioViewSet(viewsets.ModelViewSet):
    queryset = Studio.objects.all()
    serializer_class = StudioSerializer


    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    
    @action(detail=True, methods=["get", "post"])
    def availability(self, request, pk=None):
        studio = self.get_object()

        if request.method == "GET":
            qs = DefaultWeeklyAvailability.objects.filter(studio=studio)
            serializer = DefaultWeeklyAvailabilitySerializer(qs, many=True)
            return Response(serializer.data)

        if request.method == "POST":
            serializer = DefaultWeeklyAvailabilitySerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save(studio=studio)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    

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


    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    
    
    
#----------------------------------------------------------------------#
#   Vue pour la gestion des disponibilités hebdomadaires par défaut    #
#----------------------------------------------------------------------#
class DefaultWeeklyAvailabilityViewSet(viewsets.ModelViewSet):
    queryset = DefaultWeeklyAvailability.objects.all()
    serializer_class = DefaultWeeklyAvailabilitySerializer





#----------------------------------------------------------------------#
#     POur le crud des periods servant à reserver une session          #
#----------------------------------------------------------------------#
class PeriodViewSet(viewsets.ModelViewSet):
    queryset = Period.objects.all()
    serializer_class = PeriodSerializer
    
    
    
    
#----------------------------------------------------------------------#
#                    POur le crud des sessions photos                  #
#----------------------------------------------------------------------#
class PhotographySessionViewSet(viewsets.ModelViewSet):
    queryset = PhotographySession.objects.all()
    serializer_class = PhotographySessionSerializer

    def get_queryset(self):
        queryset = PhotographySession.objects.all()
        client_id = self.request.query_params.get('client', None)
        if client_id is not None:
            queryset = queryset.filter(client_id=client_id)
        return queryset




#----------------------------------------------------------------------#
#                    Pour le crud des paniers                          #
#----------------------------------------------------------------------#
class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer

    def get_queryset(self):
        queryset = Cart.objects.all()
        client_id = self.request.query_params.get('client', None)
        if client_id is not None:
            queryset = queryset.filter(client_id=client_id)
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




#----------------------------------------------------------------------#
#                    Pour le crud des paiements                        #
#----------------------------------------------------------------------#
class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

    def get_queryset(self):
        queryset = Payment.objects.all()
        client_id = self.request.query_params.get('client', None)
        if client_id is not None:
            queryset = queryset.filter(cart__client_id=client_id)
        return queryset

    @action(detail=True, methods=['post'])
    def process_payment(self, request, pk=None):
        payment = self.get_object()

        if payment.status == 'pending':
            payment.status = 'completed'
            payment.payment_date = request.data.get('payment_date')
            payment.save()

            # Marquer le panier comme payé
            payment.cart.status = 'paid'
            payment.cart.save()

            serializer = self.get_serializer(payment)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Paiement déjà traité'}, status=status.HTTP_400_BAD_REQUEST)

