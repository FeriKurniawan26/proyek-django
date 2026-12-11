from django import forms
<<<<<<< HEAD
from .models import Post, Comment

=======
from .models import Post
>>>>>>> 4481dc479c561b3b35411854b4ba44ce2c7c6ac5

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
<<<<<<< HEAD
        fields = ('title', 'text',)


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('author', 'text',)
=======
        fields = ('title', 'text', 'header_image',)
>>>>>>> 4481dc479c561b3b35411854b4ba44ce2c7c6ac5
