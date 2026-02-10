from django.urls import path, include
from rest_framework.routers import DefaultRouter
from main.views import CartViewSet, MediaViewSet, PaymentViewSet, StudioViewSet, PhotographySetViewSet, PhotographySessionViewSet, StatsView

router = DefaultRouter()
router.register(r'studios', StudioViewSet)
router.register(r'decos', PhotographySetViewSet)
router.register(r'medias', MediaViewSet )
router.register(r'sessions', PhotographySessionViewSet )
router.register(r'carts', CartViewSet)
router.register(r'payments', PaymentViewSet)

urlpatterns = [
    path('stats/', StatsView.as_view(), name='stats'),
    path('', include(router.urls)),
]
