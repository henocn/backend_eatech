from rest_framework import serializers
from main.models import DefaultWeeklyAvailability, Equipment, Furniture, Media, Payment, Period, PhotographySession, PhotographySet, SpecialAvailability, Studio




#----------------------------------------------------------------------#
#        Serializers pour la gestion du studio photographique          #
#----------------------------------------------------------------------#
class StudioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Studio
        fields = '__all__'





#----------------------------------------------------------------------#
#        Serializers pour la gestion des décors photographiques        #
#----------------------------------------------------------------------#
class PhotographySetSerializer(serializers.ModelSerializer):
    class Meta:
        model = PhotographySet
        fields = '__all__'