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
#              Serializers pour la gestion des equipments              #
#----------------------------------------------------------------------#
class EquipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipment
        fields = '__all__'




#----------------------------------------------------------------------#
#        Serializers pour la gestion des meubles photographiques       #
#----------------------------------------------------------------------#
class FurnitureSetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Furniture
        fields = '__all__'




#----------------------------------------------------------------------#
#        Serializers pour la gestion des décors photographiques        #
#----------------------------------------------------------------------#
class PhotographySetSerializer(serializers.ModelSerializer):
    furnitures = FurnitureSetSerializer(many=True, read_only=True)
    equipments = EquipmentSerializer(many=True, read_only=True)
    pub_medias = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    class Meta:
        model = PhotographySet
        fields = ["id", "name", "short_description", "full_description", "max_persons", "hour_price", "created_at", "updated_at",  "furnitures", "equipments", "pub_medias"]