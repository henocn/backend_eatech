from rest_framework import serializers
from main.models import DefaultWeeklyAvailability, Equipment, Furniture, Media, Payment, Period, PhotographySession, PhotographySet, SpecialAvailability, Studio




#----------------------------------------------------------------------#
#        Serializers pour la gestion du media photographique           #
#----------------------------------------------------------------------#
class MediaSerializer(serializers.ModelSerializer):
    file = serializers.SerializerMethodField()

    class Meta:
        model = Media
        fields = ['id', 'file', 'file_type', 'created_at']
        read_only_fields = ['file_type', 'created_at']


    def get_file(self, obj):
        if not obj.file:
            return None
        request = self.context.get('request') if hasattr(self, 'context') else None
        try:
            url = obj.file.url
        except Exception:
            return None
        if request is not None:
            return request.build_absolute_uri(url)
        return url





#----------------------------------------------------------------------#
#        Serializers pour la gestion du studio photographique          #
#----------------------------------------------------------------------#
class StudioSerializer(serializers.ModelSerializer):
    pub_medias = MediaSerializer(many=True, read_only=True)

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
    class Meta:
        model = PhotographySet
        fields = '__all__'


class PhotographySetSerializerCust(serializers.ModelSerializer):
    furnitures = FurnitureSetSerializer(many=True, read_only=True)
    equipments = EquipmentSerializer(many=True, read_only=True)
    pub_medias = MediaSerializer(many=True, read_only=True)

    class Meta:
        model = PhotographySet
        fields = ["id", "name", "short_description", "full_description", "max_persons", "hour_price", "created_at", "updated_at",  "furnitures", "equipments", "pub_medias"]





#----------------------------------------------------------------------#
#    Serializers pour la gestion des disponibilités par défaut         #
#----------------------------------------------------------------------#
class DefaultWeeklyAvailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DefaultWeeklyAvailability
        fields = ["id", "studio", "day", "start_hour", "end_hour",]
        read_only_fields = ["id", "studio"]