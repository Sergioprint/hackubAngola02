from django.shortcuts import get_object_or_404
from .models import Profile

class ProfileService:
    @staticmethod
    def get_profile(username):
        return get_object_or_404(
            Profile.objects.select_related
            ("user")
            .prefetch_related('skills','user_projects'), user_username=username

        )