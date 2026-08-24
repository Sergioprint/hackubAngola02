from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.shortcuts import get_object_or_404
from posts.models import Post
from notificacao.services import create_notificacao
from .models import Like,Comment

  
#============Criar likes===================#
@login_required
def like_post(request, post_id):
    if request.method !='POST':
        return JsonResponse(
            {
                "error":"Método inválido"
            },
            status=405
        )
    post=get_object_or_404(
        Post, id=post_id
    )
    like = Like.objects.filter(
        user=request.user,
        post=post
    ).first()

    if like:
        like.delete()
        liked=False
    else:
        #====Criar likes===================#
        Like.objects.create(user=request.user,post=post)
        liked=True

        create_notificacao(
            remetente=request.user,
            beneficiario=post.organizacao.user,
            tipo_notificacao='like',
            post=post
                           )

    total_likes=Like.objects.filter(post=post).count()
    return JsonResponse(
        {
            "liked":liked,
            "total_likes":total_likes
        }
    )
@login_required
@require_POST
def comentario(request,post_id):
    if request.method !='POST':
        return JsonResponse(
            {'error': 'Método não permitido'},
            status=405
        )
    post=get_object_or_404(Post, id=post_id)
    texto=request.POST.get('texto').strip()

    if not texto:
        return JsonResponse(
            {'error':'O comentário não pode está vazio'
            },
            status=400
            )

    post=Post.objects.get(id=post_id)
    comentario=Comment.objects.create(
        user=request.user,
        post=post,
        texto=texto
        )
    html=render_to_string(
        'components/comentario.html',
        {
            'comentario':comentario
        }, request=request
    )
    total_comentario=Comment.objects.filter(post=post).count()
    return JsonResponse(
        {
            'sucesso':True,
            'html':html,
            'total_comentario':total_comentario
        }
    )