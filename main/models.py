from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()




#----------------------------------------------------------------------#
#                   Modèle de média (photo/vidéo)                      #
#----------------------------------------------------------------------#
class Media(models.Model):
    file = models.FileField(upload_to='medias/')
    file_type = models.CharField(max_length=50, choices=[
        ('image', 'Image'),
        ('video', 'Vidéo'),
        ('other', 'Autre'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Média'
        verbose_name_plural = 'Médias'

    def __str__(self):
        return f"Media: {self.file}"
    




#----------------------------------------------------------------------#
#            Models pour la gestion du studio photographique           #
#----------------------------------------------------------------------#
class Studio(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='studio/', blank=True, null=True)
    location = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Studio'
        verbose_name_plural = 'Studios'

    def __str__(self):
        return self.name





#----------------------------------------------------------------------#
#         Model pour les meubles dans un décor photographique          #
#----------------------------------------------------------------------#
class Furniture(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='furniture/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    quantity = models.PositiveIntegerField(default=1)
    
    class Meta:
        verbose_name = 'Meuble'
        verbose_name_plural = 'Meubles'

    def __str__(self):
        return self.name





#----------------------------------------------------------------------#
#                   Modèle d'équipement du studio                      #
#----------------------------------------------------------------------#
class Equipment(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='equipment/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    quantity = models.PositiveIntegerField(default=1)
    
    class Meta:
        verbose_name = 'Équipement'
        verbose_name_plural = 'Équipements'

    def __str__(self):
        return self.name





#----------------------------------------------------------------------#
#            Modèle d'ensemble photographique (décor)                  #
#----------------------------------------------------------------------#
class PhotographySet(models.Model):
    name = models.CharField(max_length=255)
    short_description = models.CharField(max_length=500, blank=True, null=True)
    full_description = models.TextField(blank=True, null=True)
    max_persons = models.PositiveIntegerField(default=1)
    hour_price = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE, related_name='photography_sets')
    pub_medias = models.ManyToManyField(Media, related_name='photography_sets', blank=True)
    
    
    class Meta:
        verbose_name = 'Set photographique'
        verbose_name_plural = 'Sets photographiques'

    def __str__(self):
        return self.name





#----------------------------------------------------------------------#
#        Modèles de gestion des disponibilités du studio               #
#----------------------------------------------------------------------#
class DefaultWeeklyAvailability(models.Model):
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
        verbose_name = 'Disponibilité hebdomadaire'
        verbose_name_plural = 'Disponibilités hebdomadaires'

    def __str__(self):
        return f"{self.studio.name} - {self.get_day_display()}"





#----------------------------------------------------------------------#
#          Modèle de disponibilité spéciale (exceptions)               #
#----------------------------------------------------------------------#
class SpecialAvailability(models.Model):
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE, related_name='special_availabilities')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    available = models.BooleanField(default=True)
    reason = models.CharField(max_length=255, blank=True, null=True)
    
    class Meta:
        verbose_name = 'Disponibilité spéciale'
        verbose_name_plural = 'Disponibilités spéciales'

    def __str__(self):
        return f"{self.studio.name} - {self.date}"





#----------------------------------------------------------------------#
#        Modèles pour la gestion des sessions photographiques          #
#----------------------------------------------------------------------#
class Period(models.Model):
    day = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    
    class Meta:
        verbose_name = 'Période'
        verbose_name_plural = 'Périodes'

    def __str__(self):
        return f"{self.day} ({self.start_time} - {self.end_time})"





#----------------------------------------------------------------------#
#        Modèles pour la gestion des sessions photographiques          #
#----------------------------------------------------------------------#
class PhotographySession(models.Model):
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('confirmed', 'Confirmée'),
        ('completed', 'Complétée'),
        ('cancelled', 'Annulée'),
    ]
    
    client = models.ForeignKey('users.Client', on_delete=models.CASCADE, related_name='photography_sessions')
    photography_set = models.ForeignKey(PhotographySet, on_delete=models.CASCADE, related_name='sessions')
    periods = models.ManyToManyField(Period, related_name='sessions')
    equipments = models.ManyToManyField(Equipment, blank=True)
    furnitures = models.ManyToManyField(Furniture, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    medias = models.ManyToManyField(Media, related_name='sessions', blank=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    
    class Meta:
        verbose_name = 'Session photographique'
        verbose_name_plural = 'Sessions photographiques'

    def __str__(self):
        return f"Session: {self.client.user.username} - {self.photography_set.name}"


        





#----------------------------------------------------------------------#
#                   Modèle de gestion du panier                        #
#----------------------------------------------------------------------#
class Cart(models.Model):
    STATUS_CHOICES = [
        ('active', 'Actif'),
        ('paid', 'Payé'),
        ('abandoned', 'Abandonné'),
        ('expired', 'Expiré'),
    ]

    client = models.ForeignKey('users.Client', on_delete=models.CASCADE, related_name='carts')
    photography_sessions = models.ManyToManyField(PhotographySession, related_name='carts', blank=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expires_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        verbose_name = 'Panier'
        verbose_name_plural = 'Paniers'
        ordering = ['-created_at']

    def __str__(self):
        return f"Panier de {self.client.user.username} - {self.status}"

    def add_session(self, session):
        if session.status == 'pending':
            self.photography_sessions.add(session)
            self.save()
            return True
        return False

    def remove_session(self, session):
        self.photography_sessions.remove(session)
        self.save()

    def get_total_price(self):
        total = 0
        for session in self.photography_sessions.all():
            hours = 0
            for period in session.periods.all():
                duration = period.end_time.hour - period.start_time.hour
                hours += duration
            total += hours * session.photography_set.hour_price
        return total

    def get_session_count(self):
        return self.photography_sessions.count()

    def clear_cart(self):
        self.photography_sessions.clear()
        self.save()

    def mark_as_paid(self):
        self.status = 'paid'
        self.save()




#----------------------------------------------------------------------#
#               Modèle de gestion des paiements                        #
#----------------------------------------------------------------------#
class Payment(models.Model):
    """
    Modèle représentant un paiement effectué sur un panier.
    Le paiement porte sur l'ensemble des sessions du panier.
    """
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Espèces'),
        ('mobile', 'Mobile Money'),
    ]

    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('completed', 'Complété'),
        ('failed', 'Échoué'),
    ]

    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField(blank=True, null=True)
    payment_method = models.CharField(max_length=50, choices=PAYMENT_METHOD_CHOICES)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
    class Meta:
        verbose_name = 'Paiement'
        verbose_name_plural = 'Paiements'

    def __str__(self):
        return f"Payment #{self.id} - {self.amount}€ ({self.status})"
