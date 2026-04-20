from django.db import models

class Song(models.Model):
    title = models.CharField(max_length=100)
    artist = models.CharField(max_length=100)
    mood = models.CharField(max_length=50)

    audio_url = models.URLField(blank=True, null=True)
    audio_file = models.FileField(upload_to='songs/', blank=True, null=True)

    duration = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return self.title