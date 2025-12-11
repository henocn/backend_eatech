from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Studio(models.Model):
    """Modèle du studio photographique"""
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    pub_medias = models.ImageField(upload_to='studio/', blank=True, null=True)
    
    class Meta:
        db_table = 'studios'
    
    def __str__(self):
        return self.name


class Furniture(models.Model):
    """Modèle de meuble/mobilier du studio"""
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE, related_name='furnitures')
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='furniture/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    quantity = models.PositiveIntegerField(default=1)
    
    class Meta:
        db_table = 'furnitures'
    
    def __str__(self):
        return self.name


class Equipment(models.Model):
    """Modèle d'équipement du studio"""
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE, related_name='equipments')
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='equipment/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    quantity = models.PositiveIntegerField(default=1)
    
    class Meta:
        db_table = 'equipments'
    
    def __str__(self):
        return self.name


class Media(models.Model):
    """Modèle de média (photo/vidéo)"""
    file = models.FileField(upload_to='medias/')
    file_type = models.CharField(max_length=50, choices=[
        ('image', 'Image'),
        ('video', 'Vidéo'),
        ('other', 'Autre'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'medias'
    
    def __str__(self):
        return f"Media: {self.file}"


class PhotographySet(models.Model):
    """Modèle d'ensemble photographique"""
    name = models.CharField(max_length=255)
    short_description = models.CharField(max_length=500, blank=True, null=True)
    full_description = models.TextField(blank=True, null=True)
    max_persons = models.PositiveIntegerField(default=1)
    hour_price = models.DecimalField(max_digits=10, decimal_places=2)
    backdrop_image = models.ImageField(upload_to='photography_sets/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Relations many-to-many
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE, related_name='photography_sets')
    equipments = models.ManyToManyField(Equipment, related_name='photography_sets')
    furnitures = models.ManyToManyField(Furniture, related_name='photography_sets')
    pub_medias = models.ManyToManyField(Media, related_name='photography_sets', blank=True)
    
    class Meta:
        db_table = 'photography_sets'
    
    def __str__(self):
        return self.name


class DefaultWeeklyAvailability(models.Model):
    """Disponibilité hebdomadaire par défaut"""
    DAY_CHOICES = [
        (0, 'Lundi'),
        (1, 'Mardi'),
        (2, 'Mercredi'),
        (3, 'Jeudi'),
        (4, 'Vendredi'),
        (5, 'Samedi'),
        (6, 'Dimanche'),
    ]
    
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE, related_name='default_availabilities')
    day = models.IntegerField(choices=DAY_CHOICES)
    start_hour = models.TimeField()
    end_hour = models.TimeField()
    
    class Meta:
        db_table = 'default_weekly_availabilities'
        unique_together = ('studio', 'day')
    
    def __str__(self):
        return f"{self.studio.name} - {self.get_day_display()}"


class SpecialAvailability(models.Model):
    """Disponibilité spéciale (exceptions)"""
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE, related_name='special_availabilities')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    available = models.BooleanField(default=True)
    reason = models.CharField(max_length=255, blank=True, null=True)
    
    class Meta:
        db_table = 'special_availabilities'
    
    def __str__(self):
        return f"{self.studio.name} - {self.date}"


class Period(models.Model):
    """Modèle de période (journée)"""
    day = models.DateField()
    start = models.TimeField()
    end = models.TimeField()
    
    class Meta:
        db_table = 'periods'
    
    def __str__(self):
        return f"{self.day} ({self.start} - {self.end})"


class PhotographySession(models.Model):
    """Modèle de session photographique"""
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('confirmed', 'Confirmée'),
        ('completed', 'Complétée'),
        ('cancelled', 'Annulée'),
    ]
    
    client = models.ForeignKey('users.Client', on_delete=models.CASCADE, related_name='photography_sessions')
    photography_set = models.ForeignKey(PhotographySet, on_delete=models.CASCADE, related_name='sessions')
    periods = models.ManyToManyField(Period, related_name='sessions')
    confirmed = models.BooleanField(default=False)
    payment = models.OneToOneField('Payment', on_delete=models.SET_NULL, null=True, blank=True, related_name='session')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    medias = models.ManyToManyField(Media, related_name='sessions', blank=True)
    
    class Meta:
        db_table = 'photography_sessions'
    
    def __str__(self):
        return f"Session: {self.client.user.username} - {self.photography_set.name}"


class Payment(models.Model):
    """Modèle de paiement"""
    PAYMENT_METHOD_CHOICES = [
        ('card', 'Carte bancaire'),
        ('cash', 'Espèces'),
        ('transfer', 'Virement'),
        ('check', 'Chèque'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('completed', 'Complété'),
        ('failed', 'Échoué'),
        ('refunded', 'Remboursé'),
    ]
    
    session = models.OneToOneField(PhotographySession, on_delete=models.CASCADE, related_name='payment_ref')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payed = models.BooleanField(default=False)
    payment_date = models.DateField(blank=True, null=True)
    payment_method = models.CharField(max_length=50, choices=PAYMENT_METHOD_CHOICES)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'payments'
    
    def __str__(self):
        return f"Payment #{self.id} - {self.amount}€"
