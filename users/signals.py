from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_auth_token(sender, instance=None, created=False, **kwargs):
    """Create an authentication token for each newly created user.

    Uses DRF's Token model when available. If DRF authtoken isn't installed,
    this quietly does nothing (the project can instead use JWT or another solution).
    """
    if not created:
        return
    
    try:
        from rest_framework.authtoken.models import Token
        # Only create token if Token is a concrete model (not abstract)
        if not Token._meta.abstract:
            Token.objects.get_or_create(user=instance)
    except Exception:
        # Silently fail if authtoken is not available or Token is abstract
        pass
