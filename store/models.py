from django.db import models

class Movie(models.Model):
    code = models.CharField(max_length=20, unique=True)  # Admin bergan kod
    title = models.CharField(max_length=255)            # Kino nomi
    duration = models.CharField(max_length=50)          # Davomiyligi
    genre = models.CharField(max_length=100)            # Janri
    file = models.FileField(upload_to='movies/')        # Kino fayl
    views = models.PositiveIntegerField(default=0)      # Nechta odam ko‘rgan

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.code})"
