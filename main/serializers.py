from rest_framework import serializers
from main.models import DefaultWeeklyAvailability, Equipment, Furniture, Media, Payment, Period, PhotographySession, PhotographySet, SpecialAvailability, Studio




#----------------------------------------------------------------------#
#        Serializers pour la gestion du studio photographique          #
#----------------------------------------------------------------------#
class StudioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Studio
        fields = '__all__'