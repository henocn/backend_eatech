from django.db import models
from django.contrib.auth.models import AbstractUser



#----------------------------------------------------------------------#
#                     Modèle utilisateur personnalisé                  #
#----------------------------------------------------------------------#
class User(AbstractUser):
    email = models.EmailField(unique=True)
    
    # Override related names to avoid clashes with auth.User
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name='custom_users',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name='custom_user_set',
    )
    
    class Meta:
        db_table = 'users'
        verbose_name = 'Utilisateur'
        verbose_name_plural = 'Utilisateurs'
    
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
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, verbose_name='Rôle')
    can_login = models.BooleanField(default=False)
    speciality = models.CharField(max_length=100, blank=True, null=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='internal_user')
    
    class Meta:
        verbose_name = 'Utilisateur interne'
        verbose_name_plural = 'Utilisateurs internes'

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
    
    class Meta:
        verbose_name = 'Client'
        verbose_name_plural = 'Clients'
        ordering = ['-created_at']

    def __str__(self):
        return f"Client: {self.user.username}"
