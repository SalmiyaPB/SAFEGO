from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from accounts.models import Profile
from .models import Driver

@receiver(post_save, sender=Profile)
def create_driver_for_user(sender, instance, **kwargs):
    if instance.role == 'DRIVER':
        Driver.objects.get_or_create(user=instance.user)
