from django.urls import path
from . import views

urlpatterns = [
    path('detection/', views.detection, name='detection'),
    path('history/', views.prediction_history, name='history'),
    path('feedback/', views.feedback_view, name='feedback'),
    path('recommendation/', views.fertilizer_recommendation, name='recommendation'),
]
