
from django.db import models


class Crop(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    fertilizer_guidance = models.TextField(blank=True)
    nutrient_management = models.TextField(blank=True)
    application_note = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Disease(models.Model):
    crop = models.ForeignKey(
        Crop,
        on_delete=models.CASCADE,
        related_name='diseases'
    )
    name = models.CharField(max_length=150)
    symptoms = models.TextField()
    description = models.TextField(blank=True)
    recommendation = models.TextField(blank=True)

    def __str__(self):
        return f"{self.crop.name} - {self.name}"


class Prediction(models.Model):
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE
    )
    crop = models.ForeignKey(
        Crop,
        on_delete=models.CASCADE
    )
    disease = models.ForeignKey(
        Disease,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    leaf_image = models.ImageField(upload_to='predictions/')
    confidence = models.FloatField(null=True, blank=True)
    prediction_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.crop.name}"


class Feedback(models.Model):
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE
    )

    rating = models.IntegerField(
        choices=[
            (1, 'Poor'),
            (2, 'Fair'),
            (3, 'Good'),
            (4, 'Very Good'),
            (5, 'Excellent')
        ]
    )

    message = models.TextField()

    feedback_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.rating}/5"
