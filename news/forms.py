from django import forms
from django.forms import inlineformset_factory
from .models import News, NewsImage

class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title', 'published_at', 'body']
        widgets = {
            'published_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'title': forms.TextInput(attrs={'placeholder': 'Title'}),
            'body': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Write your news text here...'}),
        }

class NewsImageForm(forms.ModelForm):
    class Meta:
        model = NewsImage
        fields = ['image']

NewsImageFormSet = inlineformset_factory(
    News, NewsImage, form=NewsImageForm, fields=['image'], extra=3, can_delete=True
)
