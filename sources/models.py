from django.db import models
from organizations.models import Organizacao

class Source(models.Model):
    SOURCE_TYPES=[
    ('api','API'),
    ('scraping','Scraping'),
    ('admin','Admin'),
    ]
    organizacao=models.ForeignKey(Organizacao,on_delete=models.CASCADE,related_name='sources')

    nome=models.CharField(max_length=20,choices=SOURCE_TYPES)
    url=models.URLField()
    activo=models.BooleanField(default=True)
    last_checked=models.DateTimeField(blank=True,null=True)

    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.organizacao.nome}-{self.nome}'