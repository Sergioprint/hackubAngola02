from django.urls import path
from .views import profile,Project,Dashboard,Meus_posts

urlpatterns = [
    path('<str:username>/',profile, name='profile'),
    path('profile/<str:username>/project',Project, name='project'),
    path('dashboard',Dashboard, name='dashboard'),
    path('dashboard/publicacoes/',Meus_posts, name='meus_posts'),
  
    
]
