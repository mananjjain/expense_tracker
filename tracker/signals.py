from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Category


@receiver(post_save, sender=User)
def create_default_categories(sender, instance, created, **kwargs):
    """Create default categories when a new user is created"""
    if created:
        default_categories = [
            "Food & Dining",
            "Transportation",
            "Entertainment",
            "Utilities & Bills",
            "Shopping",
            "Health & Medical",
            "Education",
            "Other",
        ]
        for cat_name in default_categories:
            Category.objects.get_or_create(user=instance, name=cat_name)
