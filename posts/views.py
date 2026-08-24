from django.shortcuts import render, get_list_or_404
from .models import Post
from .services import PostService
from users.models import Profile

# Create your views here.
def home(request):
    posts=PostService.get_feed()
    
    return render(request,'feed/home.html',{"posts":posts})


def post_detail_view(request,post_id):
    post=get_list_or_404(
        Post.objects.select_related('organizacao','source'),
        id=post_id
    )
    context={
        'post':post
    }
    return render(request,'components/feed/post_detail.html',context)

