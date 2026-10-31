from django.shortcuts import render
from .service import ProfileService,DashboardService
from django.shortcuts import render, get_object_or_404
from .models import User
from posts.models import Post
from .models import Project as pj
from django.contrib.auth.decorators import login_required


def Dashboard(request):
    context=DashboardService.get_dashboard(request.user)
    return render(request,'dashboard/index.html',context)


@login_required
def Meus_posts(request):
    posts=Post.objects.filter(
        organizacao__user=request.user
        ).order_by('-created_at')

    context={
        'posts':posts
    }

    return (request,'dashboard/meus_posts.html',context)


def profile(request, username):

    profile=ProfileService.get_profile(username)
   
    context={
        'profile':profile
    }
    return render(request, 'users/profile.html',context)

@property
def reputacao(self):
    pontos=0
    pontos+=self.user.projects.count()*30
    pontos+=self.user.posts.count()*5
    pontos+=self.total_seguidores*2

    return pontos

def Project(request,username):
    profile_user=get_object_or_404(User,username=username)
    projects=pj.objects.all()
    project_in=profile_user.projects.all()

    context={
        'project_in':project_in,
        'projects':projects
    }
    return render(request, 'users/project/project.html',context)