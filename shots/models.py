from django.db import models

class Shot(models.Model):

    title = models.CharField(max_length=120)

    designer_name = models.CharField(max_length=80)

    image = models.ImageField(upload_to='shots/')

    likes = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title