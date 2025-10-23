from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'What\'s on your mind?',
                'maxlength': 200
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Share your thoughts...',
                'rows': 4
            }),
            'image': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'Image URL (optional)'
            })
        }