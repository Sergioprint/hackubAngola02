from django.db.models import Prefetch
from .models import Post
from django.db.models import Count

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

