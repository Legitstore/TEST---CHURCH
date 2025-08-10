from django.db import models

# Create your models here.


from django.contrib.auth.models import User
# Create your models here.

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



class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True)
    title = models.CharField(max_length=50, null=True, blank=True, choices=TITLE_CHOICES)
    bio = models.CharField(max_length=500, null=True, blank=True)
    gender = models.CharField(max_length=50, null=True, blank=True, choices=GENDER_CHOICES)
    image = models.ImageField(default='avatar.PNG', upload_to='pastors_folder/', null=True, blank=True)
    phone = models.CharField(max_length=500, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Profile of {self.user.username}'
    
    @property
    def imageURL(self):
        try:
            url = self.image.url
        except:
            url = ""
        return url  
    # @property
    # def imageURL(self):
    #     if self.image and hasattr(self.image, 'url'):
    #         return self.image.url
    #     return ""
    
    def save(self, *args, **kwargs):
        try:
            old = Profile.objects.get(pk=self.pk)
            if old.image and old.image != self.image:
                old.image.delete(save=False)
        except Profile.DoesNotExist:
            pass
        super().save(*args, **kwargs)

     