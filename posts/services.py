from django.db.models import Prefetch
from .models import Post
from django.db.models import Count

from django.db import transaction


class PostService:

    @staticmethod
    @transaction.atomic
    def create_post(*, form, organizacao):
        post = form.save(commit=False)
        post.organizacao = organizacao
        post.save()

        return post

    @staticmethod
    @transaction.atomic
    def update_post(*, post, form):
        post = form.save()
        return post

    @staticmethod
    @transaction.atomic
    def delete_post(*, post):
        post.delete()

class PostService:
    @staticmethod
    def get_feed():
        return(
            Post.objects.select_related(
                "organizacao",
                "source"
            ).prefetch_related(
            'likes',
            'comments',
            'shares',
            'favorites',
        )
        .annotate(
            total_likes=Count('likes'),
            total_comentario=Count('comments'),
            total_favorito=Count('favorites'),
            total_partilha=Count('shares'),
        )
        .order_by('-publicado_em')
    )
    @staticmethod
    def get_post(pk):
        return(
            Post.objects.select_related(
                "organizacao",
                "source"
            ).prefetch_related(
            'likes',
            'comements',
            'shares',
            'favorites',
        )
        .get(pk=pk)
        .order_by('-publicado_em')
    )

