from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver

try:
    from rest_framework.authtoken.models import Token
except Exception:
    Token = None


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_auth_token(sender, instance=None, created=False, **kwargs):
    """Create an authentication token for each newly created user.

    Uses DRF's Token model when available. If DRF authtoken isn't installed,
    this quietly does nothing (the project can instead use JWT or another solution).
    """
    if not created:
        return
    if Token is None:
        return
    Token.objects.get_or_create(user=instance)
