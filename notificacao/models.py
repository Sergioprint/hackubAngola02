from django.db import models
from django.conf import settings
from django.contrib.auth.models import User
from posts.models import Post

# Create your models here.
class Notificacao(models.Model):
    TYPERS=[
        ('like','Like'),
        ('comment','Comentário'),
        ('follow','Seguidor'),
        ('share','Partilha'),
        ('project','Projecto'),
    ]
    beneficiario=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notificacao')

    remetente=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='enviado_notificacao')

    post=models.ForeignKey(Post, on_delete=models.CASCADE, blank=True, null=True)
    notificacao=models.CharField(max_length=20, choices=TYPERS)

    is_lida=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_created=True)

    class Meta:
        ordering=['-created_at']

    def __str__(self):
        return f'{self.remetente} -> {self.beneficiario}'