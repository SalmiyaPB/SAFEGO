from django import forms
from .models import Bus, Route, Student, Parent, BusStop

class BusForm(forms.ModelForm):
    class Meta:
        model = Bus
        fields = '__all__'


class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = '__all__'


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'


from django.contrib.auth.models import User

class ParentForm(forms.ModelForm):
    # Option to select existing user or create new one
    new_parent_username = forms.CharField(max_length=150, required=False, label="New Parent Username")
    new_parent_password = forms.CharField(widget=forms.PasswordInput, required=False, label="New Parent Password")
    
    class Meta:
        model = Parent
        fields = ['user', 'student']
        labels = {
            'user': 'Existing Parent User'
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter 'user' queryset to show only users with 'PARENT' role
        # We need to query Users whose Profile role is PARENT
        from accounts.models import Profile
        self.fields['user'].queryset = User.objects.filter(profile__role='PARENT')
        self.fields['user'].required = False  # Not required if creating new

    def clean(self):
        cleaned_data = super().clean()
        user = cleaned_data.get('user')
        new_username = cleaned_data.get('new_parent_username')
        new_password = cleaned_data.get('new_parent_password')

        if not user and (not new_username or not new_password):
            raise forms.ValidationError("Please either select an existing parent user or provide a new username and password.")
        
        if new_username and User.objects.filter(username=new_username).exists():
            raise forms.ValidationError("A user with this username already exists.")

        return cleaned_data


class BusStopForm(forms.ModelForm):
    class Meta:
        model = BusStop
        fields = '__all__'
