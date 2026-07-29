from django.db import models
from organizations.models import Organizacao
from sources.models import Source

class Post(models.Model):
    POST_TYPES=[
        ('post', 'Publicação'),
        ('project', 'Projecto'),
        ('job', 'Vaga'),
        ('hackathon', 'Hackathon'),
        ('event', 'Evento'),
        ('concurso', 'Concurso'),
    ]
    tipo=models.CharField(max_length=20, choices=POST_TYPES, default='post')
    titulo = models.CharField(max_length=255)
    descricao = models.TextField()
    imagem = models.ImageField(upload_to='posts/', null=True, blank=True)
    categoria = models.CharField(max_length=50)
    organizacao = models.ForeignKey(
        Organizacao,
        on_delete=models.CASCADE,
        related_name='posts'
    )
    source = models.ForeignKey(
        Source,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='posts'
    )
    original_link = models.URLField()
    publicado_em = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.titulo
    
class AIAnalysis(models.Model):
    CATEGORIA_CHOICES = [
        ('hackathon', 'Hackathon'),
        ('concurso', 'Concurso de Programação'),
        ('ciberseguranca', 'Cibersegurança'),
        ('ia', 'Inteligência Artificial'),
        ('estagio', 'Estágio'),
    ]
    post = models.OneToOneField(
        Post,
        on_delete=models.CASCADE,
        related_name='ai_analysis'
    )
    categoria = models.CharField(
        max_length=50,
        choices=CATEGORIA_CHOICES
    )
    relevancia_score = models.IntegerField(default=0)
    prize = models.CharField(max_length=150, null=True, blank=True)
    deadline = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"AI Analysis - {self.post.titulo}"