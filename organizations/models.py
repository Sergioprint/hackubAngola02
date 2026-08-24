from django.db import models
from django.conf import settings
# Create your models here.
class Organizacao(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='organizacao')
    nome=models.CharField(max_length=255)
    logo=models.ImageField(upload_to='orgs/')

    website=models.URLField(null=True, blank=True)
    verified=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)

    social_link=models.URLField(null=True, blank=True)

    def __str__(self):
        return self.nome
