from rest_framework import serializers
from main.models import Cart, Equipment, Furniture, Media, Payment, PhotographySession, PhotographySet, Studio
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


class PhotographySetListSerializer(serializers.ModelSerializer):
    """Liste légère pour affichage public (accueil, sans auth)."""
    studio_id = serializers.IntegerField(source="studio.id", read_only=True)
    studio_name = serializers.CharField(source="studio.name", read_only=True)
    studio_info = serializers.SerializerMethodField()
    cover_image_url = serializers.SerializerMethodField()
    pub_medias_details = MediaSerializer(source="pub_medias", many=True, read_only=True)

    class Meta:
        model = PhotographySet
        fields = [
            "id", "name", "short_description", "hour_price", "max_persons",
            "studio_id", "studio_name", "studio_info", "cover_image_url", "pub_medias_details"
        ]

    def get_studio_info(self, obj):
        if not obj.studio:
            return None
        return {"id": obj.studio.id, "name": obj.studio.name}

    def get_cover_image_url(self, obj):
        first = obj.pub_medias.first()
        if not first or not first.file:
            return None
        request = self.context.get("request")
        if request:
            return request.build_absolute_uri(first.file.url)
        return first.file.url


class PhotographySetDetailSerializer(serializers.ModelSerializer):
    """Détail complet avec studio pour la modal 'En savoir plus'."""
    pub_medias_details = MediaSerializer(source="pub_medias", many=True, read_only=True)
    studio_details = StudioSerializer(source="studio", read_only=True)
    studio_info = serializers.SerializerMethodField()

    class Meta:
        model = PhotographySet
        fields = [
            "id", "name", "studio", "short_description", "full_description",
            "max_persons", "hour_price", "created_at", "updated_at",
            "pub_medias", "pub_medias_details", "studio_details", "studio_info"
        ]

    def get_studio_info(self, obj):
        if not obj.studio:
            return None
        return {"id": obj.studio.id, "name": obj.studio.name}


class PhotographySetSerializerCust(serializers.ModelSerializer):
    pub_medias_details = MediaSerializer(source="pub_medias", many=True, read_only=True)

    class Meta:
        model = PhotographySet
        read_only_fields = ["pub_medias_details"]
        fields = ["id", "name", "studio", "short_description", "full_description", "max_persons", "hour_price", "created_at", "updated_at", "pub_medias", "pub_medias_details"]
        
        
        
        
#----------------------------------------------------------------------#
#             Serializers pour la gestion sessions photo               #
#----------------------------------------------------------------------#
class PhotographySessionSerializer(serializers.ModelSerializer):
    client_details = ClientSerializer(source="client", read_only=True)
    class Meta:
        model = PhotographySession
        fields = ["id", "client", "client_details", "day", "start_time", "end_time", "photography_set", "equipments", "furnitures", "medias", "status", "created_at", "updated_at"]
        read_only_fields = ["id", "client_details", "created_at", "updated_at"]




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