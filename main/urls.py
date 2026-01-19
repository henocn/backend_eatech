from django.urls import path, include
from rest_framework.routers import DefaultRouter
from main.views import CartViewSet, MediaViewSet, PaymentViewSet, StudioViewSet, PhotographySetViewSet, DefaultWeeklyAvailabilityViewSet, PeriodViewSet, PhotographySessionViewSet

# Création du routeur
router = DefaultRouter()
router.register(r'studios', StudioViewSet)
router.register(r'decos', PhotographySetViewSet)
router.register(r'availability', DefaultWeeklyAvailabilityViewSet)
router.register(r'medias', MediaViewSet )
router.register(r'periods', PeriodViewSet )
router.register(r'sessions', PhotographySessionViewSet )
router.register(r'carts', CartViewSet)
router.register(r'payments', PaymentViewSet)

# Définition des URLs
urlpatterns = [
    path('', include(router.urls)),
]
