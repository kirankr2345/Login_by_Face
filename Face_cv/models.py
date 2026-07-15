from django.db import models
from django.contrib.auth.models import User

class UserImage(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,blank=True)
    face_image = models.ImageField()
    

