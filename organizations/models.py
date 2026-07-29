from django.db import models

# Create your models here.
class Organizacao(models.Model):
    nome=models.CharField(max_length=255)
    logo=models.ImageField(upload_to='orgs/')

    website=models.URLField(null=True, blank=True)
    verified=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)

    social_link=models.URLField(null=True, blank=True)

    def __str__(self):
        return self.nome
