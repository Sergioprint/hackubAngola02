from django.urls import path
from .views import profile,Project,Dashboard,Meus_posts,create_post,edit_post,delete_post

urlpatterns = [
    path('<str:username>/',profile, name='profile'),
    path('profile/<str:username>/project',Project, name='project'),

    path('dashboard',Dashboard, name='dashboard'),
    path('dashboard/publicacoes/',Meus_posts, name='meus_posts'),

    path( "dashboard/publicacoes/criar/", create_post, name="create_post"),
    path("dashboard/publicacoes/<int:post_id>/editar/",edit_post, name="edit_post"),

    path("dashboard/publicacoes/<int:post_id>/eliminar/", delete_post, name="delete_post"),

  
    
]
