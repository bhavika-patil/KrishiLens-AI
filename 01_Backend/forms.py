
from django import forms
from .models import Prediction, Feedback

class PredictionForm(forms.ModelForm):

    class Meta:
        model = Prediction
        fields = ['crop', 'leaf_image']

        widgets = {
            'crop': forms.Select(attrs={
                'class': 'form-control'
            }),
            'leaf_image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
        }

class FeedbackForm(forms.ModelForm):

    class Meta:
        model = Feedback
        fields = ['rating', 'message']

        widgets = {
            'rating': forms.Select(
                attrs={'class': 'form-control'}
            ),

            'message': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Write your feedback here...',
                    'rows': 4
                }
            ),
        }