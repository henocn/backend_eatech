from rest_framework import serializers
from django.contrib.auth import get_user_model
from users.models import Client, InternalUser
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

User = get_user_model()




#----------------------------------------------------------------------#
#              Serializer pour le modèle User général                  #
#----------------------------------------------------------------------#
class UserSerializer(serializers.ModelSerializer):
    account_type = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'account_type', 'last_name', 'is_active', 'is_staff')

    def get_account_type(self, obj):
        try:
            if hasattr(obj, 'client') and obj.client is not None:
                return 'client'
            if hasattr(obj, 'internal_user') and obj.internal_user is not None:
                return 'internal'
        except Exception:
            pass
        return 'anonymous'


class ClientSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source='user.id', read_only=True)
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)
    first_name = serializers.CharField(source='user.first_name', read_only=True)
    last_name = serializers.CharField(source='user.last_name', read_only=True)

    class Meta:
        model = Client
        fields = ('id', 'user_id', 'username', 'email', 'first_name', 'last_name', 'phone', 'address', 'created_at', 'updated_at')
        read_only_fields = ('id', 'user_id', 'created_at', 'updated_at')



#----------------------------------------------------------------------#
#          Serializers pour l'enregistrement des utilisateurs          #
#----------------------------------------------------------------------#
class ClientRegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)
    first_name = serializers.CharField(required=False, allow_blank=True)
    last_name = serializers.CharField(required=False, allow_blank=True)
    phone = serializers.CharField(required=False, allow_blank=True)
    address = serializers.CharField(required=False, allow_blank=True)

    def validate(self, attrs):
        if attrs.get('password') != attrs.get('password2'):
            raise serializers.ValidationError({'password': "Password fields didn't match."})
        if User.objects.filter(username=attrs.get('username')).exists():
            raise serializers.ValidationError({'username': 'This username is already taken.'})
        if User.objects.filter(email=attrs.get('email')).exists():
            raise serializers.ValidationError({'email': 'This email is already taken.'})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2', None)
        password = validated_data.pop('password')
        phone = validated_data.pop('phone', '')
        address = validated_data.pop('address', '')
        user_data = {
            'username': validated_data.get('username'),
            'email': validated_data.get('email'),
            'first_name': validated_data.get('first_name', ''),
            'last_name': validated_data.get('last_name', ''),
        }
        user = User.objects.create_user(**user_data, password=password)
        client = Client.objects.create(user=user, phone=phone, address=address)
        return {'user': user, 'profile': client}





#----------------------------------------------------------------------#
#     Serializers pour l'enregistrement des utilisateurs internes      #
#----------------------------------------------------------------------#
class InternalRegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)
    first_name = serializers.CharField(required=False, allow_blank=True)
    last_name = serializers.CharField(required=False, allow_blank=True)
    role = serializers.ChoiceField(choices=InternalUser.ROLE_CHOICES)
    can_login = serializers.BooleanField(default=False)
    speciality = serializers.CharField(required=False, allow_blank=True)

    def validate(self, attrs):
        if attrs.get('password') != attrs.get('password2'):
            raise serializers.ValidationError({'password': "Password fields didn't match."})
        if User.objects.filter(username=attrs.get('username')).exists():
            raise serializers.ValidationError({'username': 'This username is already taken.'})
        if User.objects.filter(email=attrs.get('email')).exists():
            raise serializers.ValidationError({'email': 'This email is already taken.'})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2', None)
        password = validated_data.pop('password')
        role = validated_data.pop('role')
        can_login = validated_data.pop('can_login', False)
        speciality = validated_data.pop('speciality', '')
        user_data = {
            'username': validated_data.get('username'),
            'email': validated_data.get('email'),
            'first_name': validated_data.get('first_name', ''),
            'last_name': validated_data.get('last_name', ''),
        }
        user = User.objects.create_user(**user_data, password=password)
        internal = InternalUser.objects.create(user=user, role=role, can_login=can_login, speciality=speciality)
        return {'user': user, 'profile': internal}





#----------------------------------------------------------------------#
#       Serializer personnalisé pour les tokens JWT                    #
#----------------------------------------------------------------------#
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # add custom claims
        token['username'] = user.username
        token['email'] = user.email
        return token

    def validate(self, attrs):
        email_or_username = attrs.get('email') or attrs.get('username')
        password = attrs.get('password')
        if email_or_username and password:
            try:
                user_obj = User.objects.get(email__iexact=email_or_username)
                attrs['username'] = user_obj.get_username()
            except User.DoesNotExist:
                pass

        data = super().validate(attrs)
        user = self.user
        data.update({
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'is_staff': user.is_staff,
            }
        })

        # account type, role, and profile id
        account_type = 'anonymous'
        role = None
        client_id = None
        internal_id = None
        try:
            if hasattr(user, 'client') and user.client is not None:
                account_type = 'client'
                client_id = user.client.id
            if hasattr(user, 'internal_user') and user.internal_user is not None:
                account_type = 'internal'
                role = user.internal_user.role
                internal_id = user.internal_user.id
        except Exception:
            pass

        data['user']['account_type'] = account_type
        data['user']['role'] = role
        data['user']['client_id'] = client_id
        data['user']['internal_id'] = internal_id

        return data
