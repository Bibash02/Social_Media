from django import forms
from .models import *

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['description', 'image', 'vedio']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']

class StoryForm(forms.ModelForm):
    class Meta:
        model = Story
        fields = ['image']

class UserUpdateForm(forms.ModelForm):
    user = forms.CharField(max_length=20, required=False)
    
    class Meta:
        model = User
        fields = ['username', 'user']