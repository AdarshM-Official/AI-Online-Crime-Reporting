from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from .models import UserProfile


class CustomUserRegistrationForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'w-full h-12 pl-10 pr-4 bg-surface-container-low border border-outline-variant rounded-md focus:border-secondary focus:ring-0 transition-all font-body-md',
            'placeholder': 'First Name',
            'id': 'r-first-name',
        })
    )
    last_name = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'w-full h-12 pl-10 pr-4 bg-surface-container-low border border-outline-variant rounded-md focus:border-secondary focus:ring-0 transition-all font-body-md',
            'placeholder': 'Last Name',
            'id': 'r-last-name',
        })
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'w-full h-12 pl-10 pr-4 bg-surface-container-low border border-outline-variant rounded-md focus:border-secondary focus:ring-0 transition-all font-body-md',
            'placeholder': 'name@example.com',
            'id': 'r-email',
        })
    )
    phone_number = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'w-full h-12 pl-10 pr-4 bg-surface-container-low border border-outline-variant rounded-md focus:border-secondary focus:ring-0 transition-all font-body-md',
            'placeholder': '+1 (555) 000-0000',
            'id': 'r-phone',
        })
    )

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'phone_number', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'w-full h-12 pl-10 pr-4 bg-surface-container-low border border-outline-variant rounded-md focus:border-secondary focus:ring-0 transition-all font-body-md',
            'placeholder': 'Choose a username',
            'id': 'r-username',
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'w-full h-12 pl-3 pr-4 bg-surface-container-low border border-outline-variant rounded-md focus:border-secondary focus:ring-0 transition-all font-body-md',
            'placeholder': '••••••••',
            'id': 'r-password1',
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'w-full h-12 pl-3 pr-4 bg-surface-container-low border border-outline-variant rounded-md focus:border-secondary focus:ring-0 transition-all font-body-md',
            'placeholder': '••••••••',
            'id': 'r-password2',
        })

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            UserProfile.objects.create(
                user=user,
                phone_number=self.cleaned_data.get('phone_number', ''),
            )
        return user


class CustomLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'w-full h-12 pl-10 pr-4 bg-surface-container-low border border-outline-variant rounded-md focus:border-secondary focus:ring-0 transition-all font-body-md',
            'placeholder': 'Username or Email',
            'id': 'l-username',
        })
        self.fields['password'].widget.attrs.update({
            'class': 'w-full h-12 pl-10 pr-4 bg-surface-container-low border border-outline-variant rounded-md focus:border-secondary focus:ring-0 transition-all font-body-md',
            'placeholder': '••••••••',
            'id': 'l-password',
        })


class UserProfileUpdateForm(forms.ModelForm):
    first_name = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-input w-full',
            'placeholder': 'First Name',
        })
    )
    last_name = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-input w-full',
            'placeholder': 'Last Name',
        })
    )
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={
            'class': 'form-input w-full',
            'placeholder': 'Email Address',
        })
    )

    class Meta:
        model = UserProfile
        fields = ('phone_number', 'address', 'profile_picture', 'bio')
        widgets = {
            'phone_number': forms.TextInput(attrs={
                'class': 'form-input w-full',
                'placeholder': '+1 (555) 000-0000',
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-input w-full',
                'rows': 3,
                'placeholder': 'Your full address',
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-input w-full',
                'rows': 4,
                'placeholder': 'Tell us a little about yourself...',
                'maxlength': 500,
            }),
            'profile_picture': forms.ClearableFileInput(attrs={
                'class': 'hidden',
                'id': 'profile-picture-input',
                'accept': 'image/*',
            }),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if self.user:
            self.fields['first_name'].initial = self.user.first_name
            self.fields['last_name'].initial = self.user.last_name
            self.fields['email'].initial = self.user.email

    def save(self, commit=True):
        profile = super().save(commit=False)
        if self.user:
            self.user.first_name = self.cleaned_data.get('first_name', self.user.first_name)
            self.user.last_name = self.cleaned_data.get('last_name', self.user.last_name)
            self.user.email = self.cleaned_data.get('email', self.user.email)
            if commit:
                self.user.save()
        if commit:
            profile.save()
        return profile


class CustomPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        input_class = 'form-input w-full'
        self.fields['old_password'].widget.attrs.update({
            'class': input_class,
            'placeholder': 'Current password',
            'id': 'old-password',
        })
        self.fields['new_password1'].widget.attrs.update({
            'class': input_class,
            'placeholder': 'New password',
            'id': 'new-password1',
        })
        self.fields['new_password2'].widget.attrs.update({
            'class': input_class,
            'placeholder': 'Confirm new password',
            'id': 'new-password2',
        })
