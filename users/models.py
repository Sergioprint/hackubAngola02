from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.contrib.auth.models import User

class User(AbstractUser):
    is_programador=models.BooleanField(default=True)
    is_empresa=models.BooleanField(default=True)
    is_universidade=models.BooleanField(default=True)

    verified=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    
class Skill(models.Model):
    nome=models.CharField(max_length=100, unique=True)
   
    def __str__(self):
       return self.nome
    
class Interest(models.Model):
    nome=models.CharField(max_length=100, unique=True)
   
    def __str__(self):
       return self.nome
   
class Project(models.Model):

    user = models.ForeignKey( settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="projects")

    titulo = models.CharField( max_length=200 )
    descricao = models.TextField()

    imagem = models.ImageField(upload_to="projects/", blank=True, null=True)
    tecnologias = models.CharField( max_length=500, blank=True)

    github = models.URLField(blank=True,null=True )
    website = models.URLField( blank=True, null=True )

    created_at = models.DateTimeField( auto_now_add=True )
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):

        return self.titulo

class Profile( models.Model):
    NIVEL_CHOICES={
        ('junior','Junior'),
        ('intermedio','Intermedio'),
        ('senior','Senior'),
        ('tech_leader','Tech Leader'),
    }
    user=models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')

    foto=models.ImageField(
        upload_to="profiles/",
        blank=True, 
        null=True
        )
    banner=models.ImageField(upload_to="banners/",blank=True,null=True)
    bio=models.TextField(blank=True)

    headline=models.CharField(max_length=150,blank=True)
    cidade=models.CharField(max_length=100,blank=True)

#========= organizações ========#
    empresa=models.CharField(max_length=150, blank=True)
    universidade=models.CharField(max_length=150, blank=True)

#========= carreira ========#
    cargo=models.CharField(max_length=150, blank=True)

    anos_experiencia=models.PositiveIntegerField(default=0)
    seguidores=models.ManyToManyField(User, related_name='seguindo', blank=True)
  
#========= redes sociais ========#
    github=models.URLField(blank=True)
    likedin=models.URLField(blank=True)
    website=models.URLField(blank=True)

    telefone=models.CharField(max_length=30,blank=True)
    pais=models.CharField(max_length=80, default='Angola')

#========= habilidades ========#
    skills=models.ManyToManyField(Skill,blank=True)
    nivel=models.CharField(max_length=20, choices=NIVEL_CHOICES, default='junior')

#========= interesse ========#
    interests=models.ManyToManyField(Interest,blank=True)
    disponivel=models.BooleanField(default=True)

    portfolio=models.URLField(blank=True)

    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.user.username
    
    @property
    def total_seguidores(self):
        return self.seguidores.count()