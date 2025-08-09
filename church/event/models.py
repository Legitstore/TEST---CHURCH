# THIS IS FOR NOTIFICATION
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from django.urls import reverse

from django.db import models
from django.utils.html import strip_tags
from django_ckeditor_5.fields import CKEditor5Field
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.models import User





TITLE_CHOICES = [
    ("", "Title"),
    ("Resident Pastor", "Resident Pastor"),
    ("Assistant Pastor", "Assistant Pastor"),
    ("Pastor", "Pastor"),
    ("Deacon", "Deacon"),
    ("Elder", "Elder"),
    ("Member", "Member"),
]

GENDER_CHOICES = [
    ("", "Gender"),
    ("Male", "Male"),
    ("Female", "Female"),
]
WORKER_POSITIONS = [
    ("", "Position"),
    ("Usher", "Usher"),
    ("Choir", "Choir"),
    ("Technical Team", "Technical Team"),
    ("Media Team", "Media Team"),
    ("Security", "Security"),
    ("Prayer Team", "Prayer Team"),
    ("Children Department", "Children Department"),
    ("Welfare", "Welfare"),
    ("Other", "Other"),
]
CONTACT_CHOICES = [
    ("", "Mr"),
    ("Mrs", "Mrs"),
    ("Pastor", "Pastor"),
    ("Deacon", "Deacon"),
    ("Doctor", "Doctor"),
    ("Engineer", "Engineer"),
    ("Apostle", "Apostle"),
    ("Minister", "Minister"),
    ("Bishop", "Bishop"),
    ("Reverend", "Reverend"),
    ("Other", "Other"),
]



# Create your models here.
class CarouselItem(models.Model):
    text1 = models.CharField(max_length=255, null=True, blank=True)
    text2 = models.CharField(max_length=255, null=True, blank=True)
    media = models.FileField(default='banner.png', upload_to='carousel_media/', null=True, blank=True)

    def is_image(self):
        return self.media.url.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))

    def is_video(self):
        return self.media.url.lower().endswith(('.mp4', '.mov', '.avi', '.webm'))

    def __str__(self):
        return f"{self.text1} | {self.text2}"
    
    def save(self, *args, **kwargs):
        try:
            old = CarouselItem.objects.get(pk=self.pk)
            if old.media and old.media != self.media:
                old.media.delete(save=False)
        except CarouselItem.DoesNotExist:
            pass
        super().save(*args, **kwargs)



class AboutPost(models.Model):
    content = CKEditor5Field(blank=True, null=True, config_name='extends')
    pastor_name = models.CharField(max_length=255, null=True, blank=True)
    
    def snippet(self, char_limit=100):
        """
        Return a clean text preview of the content without HTML tags.
        This is used for backend display and does NOT affect frontend rendering.
        """
        plain_text = strip_tags(self.content or "")
        return plain_text[:char_limit] + "..." if len(plain_text) > char_limit else plain_text

    def __str__(self):
        return self.pastor_name if self.pastor_name else "About Post"
    


class SermonSeries(models.Model):
    title = models.CharField(max_length=255, null=True, blank=True)  # "Enough is Enough"
    date = models.DateField(null=True, blank=True)  # e.g. "8th June 2025"
    image = models.ImageField(upload_to="audio_images/", null=True, blank=True)

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        try:
            old = SermonSeries.objects.get(pk=self.pk)
            if old.image and old.image != self.image:
                old.image.delete(save=False)
        except SermonSeries.DoesNotExist:
            pass
        super().save(*args, **kwargs)



class AudioSermon(models.Model):
    series = models.ForeignKey(SermonSeries, related_name='sermons', on_delete=models.CASCADE)
    title = models.CharField(max_length=255, null=True, blank=True)
    audio = models.FileField(upload_to='audio_media/', null=True, blank=True)
    pastor_name = models.CharField(max_length=255, null=True, blank=True)
    part = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        try:
            old = AudioSermon.objects.get(pk=self.pk)
            if old.audio and old.audio != self.audio:
                old.audio.delete(save=False)
        except AudioSermon.DoesNotExist:
            pass
        super().save(*args, **kwargs)



class TubeVideoSermon(models.Model):
    title = models.CharField(max_length=255, null=True, blank=True)
    video = models.FileField(upload_to='video_sermons/', null=True, blank=True)
    watch_link = models.URLField(blank=True, null=True) 

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        try:
            old = TubeVideoSermon.objects.get(pk=self.pk)
            if old.video and old.video != self.video:
                old.video.delete(save=False)
        except TubeVideoSermon.DoesNotExist:
            pass
        super().save(*args, **kwargs)



class ChurchMember(models.Model):
    first_name = models.CharField(max_length=100, null=True, blank=True)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    title = models.CharField(max_length=50, null=True, blank=True, choices=TITLE_CHOICES)
    gender = models.CharField(max_length=50, null=True, blank=True, choices=GENDER_CHOICES)
    image = models.ImageField(upload_to='church_members/', null=True, blank=True)
    phone = models.CharField(max_length=100, null=True, blank=True)
    is_worker = models.BooleanField(default=False)
    position = models.CharField(max_length=100, null=True, blank=True, choices=WORKER_POSITIONS, help_text="Select the role of the worker")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.title})"
    
    def is_new_member(self):
        return self.created_at >= timezone.now() - timedelta(days=30)
    
    def is_new_coverts(self):
        return self.created_at >= timezone.now() - timedelta(weeks=2)


    def save(self, *args, **kwargs):
        try:
            old = ChurchMember.objects.get(pk=self.pk)
            if old.image and old.image != self.image:
                old.image.delete(save=False)
        except ChurchMember.DoesNotExist:
            pass
        super().save(*args, **kwargs)



class Contact(models.Model):
    title = models.CharField(max_length=50, null=True, blank=True, choices=CONTACT_CHOICES)
    name = models.CharField(max_length=100, null=True, blank=True)
    gender = models.CharField(max_length=50, null=True, blank=True, choices=GENDER_CHOICES)
    email = models.EmailField(max_length=100, null=True, blank=True)
    phone = models.CharField(max_length=100, null=True, blank=True)
    region = models.CharField(max_length=100, null=True, blank=True)
    state = models.CharField(max_length=100, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)
    subject = models.CharField(max_length=100, null=True, blank=True)
    content = models.TextField()
    seen = models.BooleanField(default=False) 
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name or self.phone or 'Unknown Sender'}"
    
    def get_absolute_url(self):
        return reverse('messages') + f"?phone={self.phone}"
    
    @property
    def get_type(self):
        return self._meta.model_name  # will return "contact"



class Notification(models.Model):
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return self.message

    def get_link(self):
        # Assume each model has a `get_absolute_url()` method
        return self.content_object.get_absolute_url() if self.content_object else "#"
    
    
    def get_type(self):
        """Return the model name this notification is linked to."""
        return self.content_type.model  # returns e.g. "contact" or "prayerrequest"
    
    # inside your `Notification` model
  
    
class VisitorLog(models.Model):
    ip = models.GenericIPAddressField()
    path = models.CharField(max_length=200)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    # def __str__(self):
    #     return f"{self.user or 'Anonymous'} visited {self.path} at {self.timestamp}"
    
    def __str__(self):
        return f"{self.ip} visited {self.path} at {self.timestamp}"


class PrayerRequest(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    content = models.TextField()
    phone = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(max_length=100, null=True, blank=True)
    location = models.CharField(max_length=100, null=True, blank=True)
    seen = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name or self.phone}"
    
  
    def get_absolute_url(self):
        return reverse('messages') + f"?phone={self.phone}"

    
    @property
    def get_type(self):
        return self._meta.model_name  # will return "prayerrequest"
    
    


    
