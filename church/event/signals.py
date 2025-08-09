
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.contenttypes.models import ContentType
from .models import Notification, PrayerRequest, Contact

def create_notification(instance, message):
    content_type = ContentType.objects.get_for_model(instance.__class__)
    Notification.objects.create(
        content_type=content_type,
        object_id=instance.id,
        message=message
    )

# @receiver(post_save, sender=ChurchMember)
# def notify_new_member(sender, instance, created, **kwargs):
#     if created:
#         create_notification(instance, f"New member: {instance.first_name} {instance.last_name}")

# @receiver(post_save, sender=Contact)
# def notify_new_contact(sender, instance, created, **kwargs):
#     if created:
#         create_notification(instance, f"New contact message from {instance.name or 'Unknown'}")

@receiver(post_save, sender=Contact)
def notify_new_contact(sender, instance, created, **kwargs):
    if created:
        name_or_phone = instance.name or instance.phone or 'Someone'
        create_notification(instance, f"New message from {name_or_phone}")


@receiver(post_save, sender=PrayerRequest)
def notify_new_prayer_request(sender, instance, created, **kwargs):
    if created:
        name_or_phone = instance.name or instance.phone or 'Someone'
        create_notification(instance, f"New prayer request from {name_or_phone}")

