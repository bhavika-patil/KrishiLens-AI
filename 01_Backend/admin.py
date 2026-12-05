
from django.contrib import admin
from .models import Crop, Disease, Prediction, Feedback

@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Disease)
class DiseaseAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'crop')
    list_filter = ('crop',)
    search_fields = ('name',)


@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'crop', 'disease', 'prediction_date')
    list_filter = ('crop', 'disease')
    search_fields = ('user__username',)

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):

    list_display = ('id', 'user', 'rating', 'feedback_date')

    list_filter = ('rating', 'feedback_date')

    search_fields = ('user__username', 'message')