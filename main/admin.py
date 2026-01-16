from django.contrib import admin

from .models import (
    Studio, Furniture, Equipment, Media, PhotographySet,
    DefaultWeeklyAvailability, SpecialAvailability, Period,
    PhotographySession, Cart, Payment
)


@admin.register(Studio)
class StudioAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'created_at')
    search_fields = ('name', 'location')


@admin.register(Furniture)
class FurnitureAdmin(admin.ModelAdmin):
    list_display = ('name', 'quantity')
    search_fields = ('name', 'studio__name')


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'quantity')
    search_fields = ('name', 'studio__name')


@admin.register(Media)
class MediaAdmin(admin.ModelAdmin):
    list_display = ('file', 'file_type', 'created_at')
    list_filter = ('file_type',)


@admin.register(PhotographySet)
class PhotographySetAdmin(admin.ModelAdmin):
    list_display = ('name', 'studio', 'hour_price', 'max_persons')
    search_fields = ('name', 'studio__name')


@admin.register(DefaultWeeklyAvailability)
class DefaultWeeklyAvailabilityAdmin(admin.ModelAdmin):
    list_display = ('studio', 'day', 'start_hour', 'end_hour')
    list_filter = ('studio', 'day')


@admin.register(SpecialAvailability)
class SpecialAvailabilityAdmin(admin.ModelAdmin):
    list_display = ('studio', 'date', 'start_time', 'end_time', 'available')
    list_filter = ('studio', 'available')


@admin.register(Period)
class PeriodAdmin(admin.ModelAdmin):
    list_display = ('day', 'start_time', 'end_time')


@admin.register(PhotographySession)
class PhotographySessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'photography_set', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('client__user__username', 'photography_set__name')


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'status', 'get_session_count', 'get_total_price', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('client__user__username',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'cart', 'amount', 'status', 'payment_method', 'payment_date')
    list_filter = ('status', 'payment_method')
    search_fields = ('cart__client__user__username',)
