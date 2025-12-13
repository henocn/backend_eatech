from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework.validators import UniqueValidator
from django.contrib.auth.password_validation import validate_password
from users.models import Client, InternalUser

User = get_user_model()

try:
    from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
except Exception:
    TokenObtainPairSerializer = None


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'is_active', 'is_staff')


class UserRegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(
        required=True,
        validators=[UniqueValidator(queryset=User.objects.all())]
    )
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'password', 'password2', 'email', 'first_name', 'last_name')
        extra_kwargs = {
            'first_name': {'required': True},
            'last_name': {'required': True},
            'password': {'write_only': True},
        }

    def validate(self, attrs):
        if attrs.get('password') != attrs.get('password2'):
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2', None)
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data, password=password)
        return user


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)


class ClientSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True, required=False)

    class Meta:
        model = Client
        fields = ('id', 'user', 'user_id', 'phone', 'address', 'created_at', 'updated_at')

    def create(self, validated_data):
        # expect user provided via user_id or create separately
        return super().create(validated_data)


class InternalUserSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True)

    class Meta:
        model = InternalUser
        fields = ('id', 'user', 'user_id', 'role', 'can_login', 'speciality')

    def create(self, validated_data):
        return super().create(validated_data)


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


if TokenObtainPairSerializer is not None:
    class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
        @classmethod
        def get_token(cls, user):
            token = super().get_token(user)
            # add custom claims
            token['username'] = user.username
            token['email'] = user.email
            return token

        def validate(self, attrs):
            # allow login using email or username: if email provided, map to username
            email_or_username = attrs.get('email') or attrs.get('username')
            password = attrs.get('password')
            if email_or_username and password:
                # if looks like an email, try to find corresponding username
                try:
                    user_obj = User.objects.get(email__iexact=email_or_username)
                    # replace username in attrs so parent validate uses it
                    attrs['username'] = user_obj.get_username()
                except User.DoesNotExist:
                    # leave attrs as-is (might be a username)
                    pass

            data = super().validate(attrs)
            # include user info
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

            # account type and role
            account_type = 'anonymous'
            role = None
            try:
                if hasattr(user, 'client') and user.client is not None:
                    account_type = 'client'
                if hasattr(user, 'internal_user') and user.internal_user is not None:
                    account_type = 'internal'
                    role = user.internal_user.role
            except Exception:
                pass

            data['user']['account_type'] = account_type
            data['user']['role'] = role

            return data

    
