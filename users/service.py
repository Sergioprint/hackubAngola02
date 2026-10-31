from django.shortcuts import get_object_or_404
from .models import Profile,Project
from interacao.models import Comment,Like,Share,Favorite
from posts.models import Post


class ProfileService:
    @staticmethod
    def get_profile(username):
        return get_object_or_404(
            Profile.objects.select_related
            ("user").prefetch_related('skills','interests'),
            user__username=username

        )

class DashboardService:
    @staticmethod
    def get_dashboard(user):
        profile=get_object_or_404(
            Profile.objects.select_related('user').prefetch_related('skills','interests'),
            user=user
        )
        posts=Post.objects.filter(organizacao__user=user).order_by('-created_at')
        total_posts=posts.count()
      
        total_comentario=Comment.objects.filter(post__in=posts).count()
        total_project=Like.objects.filter(post__in=posts).count()
        total_favorito=Favorite.objects.filter(post__in=posts).count()
        total_partilha=Share.objects.filter(post__in=posts).count()
        context={
            'profile':profile,
            'posts':posts[:5],
            'total_comentario':total_comentario,
            'total_like':total_project,
            'total_favorito':total_favorito,
            'total_partilha':total_partilha,
            'total_posts':total_posts,
        }
        return context