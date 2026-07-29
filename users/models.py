from django.db import models
from django.contrib.auth.models import User

class Skill(models.Model):
    nome=models.CharField(max_length=100, unique=True)
   
    def __str__(self):
       return self.nome
    
class Interest(models.Model):
    nome=models.CharField(max_length=100, unique=True)
   
    def __str__(self):
       return self.nome
   


class Profile( models.Model):
    user=models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

    foto=models.ImageField(
        upload_to="profiles/",
        blank=True, 
        null=True
        )

    bio=models.TextField(blank=True)

    headline=models.CharField(max_length=150,blank=True)
    cidade=models.CharField(max_length=100,blank=True)

#=========redes sociais========#
    github=models.URLField(blank=True)
    likedin=models.URLField(blank=True)
    website=models.URLField(blank=True)

#=========habilidades========#
    skills=models.ManyToManyField(Skill,blank=True)

#=========interesse========#
    interests=models.ManyToManyField(Interest,blank=True)

    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.user.username