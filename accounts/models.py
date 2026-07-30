from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('citizen', 'Citizen'),
        ('officer', 'Police Officer'),
        ('investigator', 'Investigator'),
        ('admin', 'Administrator'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='citizen')
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    bio = models.TextField(blank=True, null=True, max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} ({self.get_role_display()})"

    def get_full_name(self):
        return self.user.get_full_name() or self.user.username

    def profile_completion(self):
        """Returns profile completion percentage."""
        fields = [
            self.user.first_name,
            self.user.last_name,
            self.user.email,
            self.phone_number,
            self.address,
            self.profile_picture,
            self.bio,
        ]
        filled = sum(1 for f in fields if f)
        return int((filled / len(fields)) * 100)

    @property
    def role_color(self):
        colors = {
            'citizen': 'blue',
            'officer': 'green',
            'investigator': 'orange',
            'admin': 'red',
        }
        return colors.get(self.role, 'blue')
