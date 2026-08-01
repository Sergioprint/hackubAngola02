from django.shortcuts import render
from .service import ProfileService

def profile(request, username):

    profile=ProfileService.get_profile(username)
    context={
        'profile':profile,
        'projects':profile.user.projects.all(),
        'posts':profile.user.posts.all()
    }
    return render(request, "user/profile.html",context)

@property
def reputacao(self):
    pontos=0
    pontos+=self.user.projects.count()*30
    pontos+=self.user.posts.count()*5
    pontos+=self.total_seguidores*2

    return pontos
