from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Model utilisateur personnalisé"""
    email = models.EmailField(unique=True)
    
    class Meta:
        db_table = 'users'
    
    def __str__(self):
        return self.username


class Permission(models.Model):
    """Modèle de permissions"""
    ACCESS_CHOICES = [
        ('view', 'Voir'),
        ('edit', 'Modifier'),
        ('delete', 'Supprimer'),
        ('admin', 'Administrateur'),
    ]
    
    accessID = models.CharField(max_length=50, unique=True)
    access_name = models.CharField(max_length=100, choices=ACCESS_CHOICES)
    description = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'permissions'
    
    def __str__(self):
        return self.access_name


class InternalUser(models.Model):
    """Utilisateur interne (employé)"""
    permission = models.ForeignKey(Permission, on_delete=models.SET_NULL, null=True, blank=True)
    can_login = models.BooleanField(default=False)
    speciality = models.CharField(max_length=100, blank=True, null=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='internal_user')
    
    class Meta:
        db_table = 'internal_users'
    
    def __str__(self):
        return f"InternalUser: {self.user.username}"


class Client(models.Model):
    """Client de la plateforme"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='client')
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'clients'
    
    def __str__(self):
        return f"Client: {self.user.username}"
