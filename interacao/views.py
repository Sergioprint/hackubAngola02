from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from posts.models import Post
from .services import InteractionService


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
    liked=InteractionService.toogle_like(
        request.user, post
    )
    return JsonResponse(
        {
            "liked":liked,
            "likes":post.likes.count()
        }
    )