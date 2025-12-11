from django.db import models
from django.contrib.auth.models import AbstractUser



#----------------------------------------------------------------------#
#                     Modèle utilisateur personnalisé                  #
#----------------------------------------------------------------------#
class User(AbstractUser):
    email = models.EmailField(unique=True)
    
    class Meta:
        db_table = 'users'
    
    def __str__(self):
        return self.username





#----------------------------------------------------------------------#
#               Modèle utilisateur interne de la plateforme            #
#----------------------------------------------------------------------#
class InternalUser(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Administrateur'),
        ('manager', 'Gestionnaire'),
        ('support', 'Support Client'),
    ]
    role = models.CharField(ROLE_CHOICES)
    can_login = models.BooleanField(default=False)
    speciality = models.CharField(max_length=100, blank=True, null=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='internal_user')
    
    
    def __str__(self):
        return f"InternalUser: {self.user.username}"





#----------------------------------------------------------------------#
#                   Modèle client de la plateforme                     #
#----------------------------------------------------------------------#
class Client(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='client')
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return f"Client: {self.user.username}"
