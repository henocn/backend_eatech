from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import viewsets, status
from main.models import Studio, PhotographySet
from main.serializers import StudioSerializer, PhotographySetSerializer, PhotographySetSerializerCust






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
    serializer_class = PhotographySetSerializer


    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)