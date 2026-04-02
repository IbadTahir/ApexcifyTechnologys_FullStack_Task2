from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Comment, Post, Profile


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    bio = forms.CharField(required=False, widget=forms.Textarea(attrs={"rows": 3}))

    class Meta:
        model = User
        fields = ("username", "email", "bio", "password1", "password2")


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["content"]
        widgets = {
            "content": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Share what is on your mind..."}
            )
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]
        widgets = {
            "content": forms.TextInput(
                attrs={"placeholder": "Write a comment...", "maxlength": 300}
            )
        }


class ProfileForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    bio = forms.CharField(
        required=False,
        max_length=32,
        widget=forms.Textarea(
            attrs={
                "rows": 4,
                "maxlength": 32,
                "placeholder": "Write a short description about yourself...",
            }
        ),
    )

    class Meta:
        model = Profile
        fields = ["bio"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.user_id:
            self.fields["username"].initial = self.instance.user.username

    def clean_username(self):
        username = self.cleaned_data["username"].strip()
        if (
            User.objects.filter(username__iexact=username)
            .exclude(pk=self.instance.user_id)
            .exists()
        ):
            raise forms.ValidationError("This name is already taken.")
        return username

    def save(self, commit=True):
        profile = super().save(commit=False)
        profile.user.username = self.cleaned_data["username"]
        if commit:
            profile.user.save()
            profile.save()
        return profile
