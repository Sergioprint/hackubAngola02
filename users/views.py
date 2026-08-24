from django.shortcuts import render
from .service import ProfileService,DashboardService
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required


def Dashboard(request):
    context=DashboardService.get_dashboard(request.user)
    return render(request,'users/dashboard.htm',context)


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
    projects=profile_user.projects.all()

    context={
        'projects':projects
    }
    return render(request, 'users/project/project.html',context)