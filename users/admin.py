from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.utils.translation import gettext_lazy as _

from .models import User, Client, InternalUser

try:
    from rest_framework.authtoken.models import Token
    HAS_TOKEN = True
except Exception:
    Token = None
    HAS_TOKEN = False


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Personal info'), {'fields': ('first_name', 'last_name', 'email')}),
        (_('Permissions'), {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        (_('Important dates'), {'fields': ('last_login', 'date_joined')}),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
    search_fields = ('username', 'email', 'first_name', 'last_name')


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'address', 'created_at')
    search_fields = ('user__username', 'phone', 'address')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(InternalUser)
class InternalUserAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'can_login', 'speciality')
    search_fields = ('user__username', 'role', 'speciality')


if HAS_TOKEN and Token is not None:
    admin.site.register(Token)

