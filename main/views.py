from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import viewsets, status
from main.models import Studio
from main.serializers import StudioSerializer






#----------------------------------------------------------------------#
#        Vue pour la gestion du studio photographique                  #
#----------------------------------------------------------------------#
class StudioViewSet(viewsets.ModelViewSet):
    queryset = Studio.objects.all()
    serializer_class = StudioSerializer


    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = StudioSerializer(instance)
        return Response(serializer.data)