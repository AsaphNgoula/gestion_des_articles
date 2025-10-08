from django import forms
from .models import Article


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
    