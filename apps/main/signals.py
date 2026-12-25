from django.contrib.auth import get_user_model
from django.db.models.signals import post_migrate
from django.dispatch import receiver

@receiver(post_migrate)
def create_superuser(sender, **kwargs):
    User = get_user_model()

    if not User.objects.filter(username="Twins").exists():
        User.objects.create_superuser(
            username="Twins",
            email="info.twinsaitech@gmail.com",
            password="Twins@026"
        )