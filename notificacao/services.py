from .models import Notificacao

# Create your views here.
def create_notificacao(remetente,beneficiario,tipo_notificacao,post):
    if remetente == beneficiario:
        return Notificacao.objects.create(
            remetente=remetente,
            beneficiario=beneficiario,
            tipo_notificacao=tipo_notificacao,
            post=post
            )