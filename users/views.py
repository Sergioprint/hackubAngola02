from django.shortcuts import render
from .service import ProfileService,DashboardService
from django.shortcuts import render, get_object_or_404
from .models import User
from posts.models import Post
from .models import Project as pj
from django.contrib.auth.decorators import login_required

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from posts.forms import PostForm
from posts.services import PostService



@login_required
def Meus_posts(request):

    user = get_object_or_404(
        User,
        user=request.user
    )

    posts = Post.objects.filter(
        user=User
    ).order_by("-created_at")

    return render(
        request,
        "users/dashboard/my_posts.html",
        {"posts": posts}
    )


@login_required
def create_post(request):

    user = get_object_or_404(
        User,
        user=request.user
    )

    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            PostService.create_post(
                form=form,
                user=user.request.user
            )

            return redirect("my_posts")

    else:
        form = PostForm()

    return render(
        request,
        "users/dashboard/post_form.html",
        {
            "form": form,
            "title": "Criar publicação"
        }
    )


@login_required
def edit_post(request, post_id):

    user = get_object_or_404(
        User,
        user=request.user
    )

    post = get_object_or_404(
        Post,
        id=post_id,
        user=request.user
    )

    if request.method == "POST":
        form = PostForm(
            request.POST,
            request.FILES,
            instance=post
        )

        if form.is_valid():
            PostService.update_post(
                post=post,
                form=form
            )

            return redirect("my_posts")

    else:
        form = PostForm(instance=post)

    return render(
        request,
        "users/dashboard/post_form.html",
        {
            "form": form,
            "title": "Editar publicação",
            "post": post
        }
    )


@login_required
def delete_post(request, post_id):

    user = get_object_or_404(
        User,
        user=request.user.id
    )

    post = get_object_or_404(
        Post,
        id=post_id,
        user=request.user.id
    )

    if request.method == "POST":
        PostService.delete_post(post=post)

    return redirect("my_posts")


def Dashboard(request):
    context=DashboardService.get_dashboard(request.user)
    return render(request,'dashboard/index.html',context)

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