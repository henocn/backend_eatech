from django.urls import path
from .views import CustomTokenObtainPairView, ClientRegisterView, InternalRegisterView
from rest_framework_simplejwt.views import TokenRefreshView


urlpatterns = [
    path('token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/client/', ClientRegisterView.as_view(), name='register_client'),
    path('register/internal/', InternalRegisterView.as_view(), name='register_internal'),
]
