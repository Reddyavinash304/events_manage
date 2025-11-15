# app1/forms.py
from django import forms

class HostForm(forms.Form):
    full_name = forms.CharField(max_length=100, label='Full Name')
    phone_number = forms.CharField(max_length=15, label='Phone Number')
    email = forms.EmailField(label='Email')
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), label='Address')
    description = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), label='About You')


class EventBookingForm(forms.Form):
    full_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={
        'placeholder': 'Full Name'
    }))
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'placeholder': 'Email'
    }))
    phone = forms.CharField(max_length=15, widget=forms.TextInput(attrs={
        'placeholder': 'Phone Number'
    }))
    guests = forms.IntegerField(min_value=1, initial=1, widget=forms.NumberInput(attrs={
        'placeholder': 'Number of Guests'
    }))
