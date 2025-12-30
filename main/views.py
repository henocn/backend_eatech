from urllib import request
from django.shortcuts import render
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import viewsets, status
from main.models import DefaultWeeklyAvailability, Media, PhotographySession, Studio, PhotographySet, Period
from main.serializers import DefaultWeeklyAvailabilitySerializer, MediaSerializer, StudioSerializer, PhotographySetSerializer, PhotographySetSerializerCust, PeriodSerializer, PhotographySessionSerializer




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

    