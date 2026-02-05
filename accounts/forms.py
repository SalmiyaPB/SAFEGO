from django import forms
from django.contrib.auth.models import User
from .models import Profile

class DriverCreationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    phone = forms.CharField(max_length=15)
    license_number = forms.CharField(max_length=50)

    class Meta:
        model = User
        fields = ['username', 'password']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])

        if commit:
            user.save()
            Profile.objects.update_or_create(
                user=user,
                defaults={'role': 'DRIVER'}
            )
            # Create or update the Driver profile
            from transport.models import Driver
            Driver.objects.update_or_create(
                user=user,
                defaults={
                    'phone': self.cleaned_data['phone'],
                    'license_number': self.cleaned_data['license_number']
                }
            )
        return user

from transport.models import Driver

class DriverForm(forms.ModelForm):
    username = forms.CharField(max_length=150)

    class Meta:
        model = Driver
        fields = ['phone', 'license_number']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.user:
            self.initial['username'] = self.instance.user.username

    def save(self, commit=True):
        driver = super().save(commit=False)
        if commit:
            driver.save()
            user = driver.user
            user.username = self.cleaned_data['username']
            user.save()
        return driver
