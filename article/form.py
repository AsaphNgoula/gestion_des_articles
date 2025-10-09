from django import forms
from .models import Article
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import User

class UserForm(UserCreationForm):
    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'last_name',
            'first_name',
            'password1',
            'password2'
        ]


class ArticleForm(forms.ModelForm):
    name=forms.CharField(label='', required=False, widget=forms.TextInput(attrs={
        'placeholder':'entrer votre nom ici'
    }))
    description=forms.CharField(label='', widget=forms.Textarea(attrs= {
            'PlaceHolder':'enter your product description',
            'rows':5,
            'cols':10
            }))
    price=forms.DecimalField(label='')




    class Meta:
        model = Article
        fields =('name','description','image', 'price')

