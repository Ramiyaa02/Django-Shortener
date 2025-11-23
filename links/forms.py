from django import forms
from .models import ShortenedURL

class URLShortenForm(forms.ModelForm):
    class Meta:
        model = ShortenedURL
        fields = ['original_url']
        widgets = {
            'original_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your long URL here...',
                'style': 'width: 400px;'
            })
        }
        labels = {
            'original_url': 'Long URL'
        }