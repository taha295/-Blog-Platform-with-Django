from django import forms
from .models import Post, Comment, Category

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'})
        }

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'category', 'tags', 'status', 'image']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make tags field optional
        self.fields['tags'].required = False
        
        # Add Bootstrap classes
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
        self.fields['tags'].widget.attrs.update({
            'class': 'form-control select2',
            'placeholder': 'Select or enter tags (optional)'
        })
        self.fields['image'].widget.attrs.update({'class': 'form-control-file'})

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['content'].widget.attrs.update({'class': 'form-control', 'rows': '3'})