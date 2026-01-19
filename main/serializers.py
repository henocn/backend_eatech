from rest_framework import serializers
from main.models import Cart, DefaultWeeklyAvailability, Equipment, Furniture, Media, Payment, Period, PhotographySession, PhotographySet, SpecialAvailability, Studio
from users.serializers import ClientSerializer, UserSerializer




#----------------------------------------------------------------------#
#        Serializers pour la gestion du media photographique           #
#----------------------------------------------------------------------#
class MediaSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Media
        fields = ['id', 'file', 'file_url', 'file_type', 'created_at']
        read_only_fields = ['created_at', 'file_url']

    def get_file_url(self, obj):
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
    pub_medias_details = MediaSerializer(source="pub_medias", many=True, read_only=True)

    class Meta:
        model = PhotographySet
        read_only_fields = ["pub_medias_details"]
        fields = ["id", "name", "studio", "short_description", "full_description", "max_persons", "hour_price", "created_at", "updated_at", "pub_medias", "pub_medias_details"]




#----------------------------------------------------------------------#
#    Serializers pour la gestion des disponibilités par défaut         #
#----------------------------------------------------------------------#
class DefaultWeeklyAvailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DefaultWeeklyAvailability
        fields = ["id", "studio", "day", "start_hour", "end_hour",]
        read_only_fields = ["id", "studio"]
        
        
        
#----------------------------------------------------------------------#
#   Serializers pour la gestion periods servant dans la reservation    #
#----------------------------------------------------------------------#
class PeriodSerializer(serializers.ModelSerializer):
    class Meta:
        model = Period
        fields = ["id", "day", "start_time", "end_time"]
        
        
        
        
        
#----------------------------------------------------------------------#
#             Serializers pour la gestion sessions photo               #
#----------------------------------------------------------------------#
class PhotographySessionSerializer(serializers.ModelSerializer):
    client_details = ClientSerializer(source="client", read_only=True)
    period_details = PeriodSerializer(source="periods", many=True, read_only=True)
    class Meta:
        model = PhotographySession
        fields = ["id", "client", "client_details", "photography_set", "periods", "period_details", "equipments", "furnitures", "medias", "status", "created_at", "updated_at"]
        read_only_fields = ["id", "client_details", "period_details", "created_at", "updated_at"]




#----------------------------------------------------------------------#
#             Serializers pour la gestion du panier                    #
#----------------------------------------------------------------------#
class CartSerializer(serializers.ModelSerializer):
    client_details = ClientSerializer(source="client", read_only=True)
    session_details = PhotographySessionSerializer(source="photography_sessions", many=True, read_only=True)
    total_price = serializers.SerializerMethodField()
    session_count = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ["id", "client", "client_details", "photography_sessions", "session_details", "total_price", "session_count", "created_at", "updated_at"]
        read_only_fields = ["id", "client_details", "session_details", "total_price", "session_count", "created_at", "updated_at"]

    def get_total_price(self, obj):
        return obj.get_total_price()

    def get_session_count(self, obj):
        return obj.get_session_count()




#----------------------------------------------------------------------#
#             Serializers pour la gestion des paiements                #
#----------------------------------------------------------------------#
class PaymentSerializer(serializers.ModelSerializer):
    cart_details = CartSerializer(source="cart", read_only=True)

    class Meta:
        model = Payment
        fields = ["id", "cart", "cart_details", "amount", "payment_date", "payment_method", "status", "created_at", "updated_at"]
        read_only_fields = ["id", "cart_details", "created_at", "updated_at"]