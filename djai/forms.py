from django import forms
from .models import Contact


class AskaiForm(forms.Form):
    question = forms.CharField(label="Ask questions about d", max_length=500,
                               widget=forms.TextInput(
                                   attrs={'class': 'form-control',
                                          'placeholder': 'e.g.What projects use Django?' }
                               ))


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter you Name', 'rows': 1}),
            'email': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter you Email','rows': 1}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Enter you message'})
        }
