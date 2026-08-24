from django.urls import path
from .views import profile,Project,Dashboard

urlpatterns = [
    path('<str:username>/',profile, name='profile'),
    path('profile/<str:username>/project',Project, name='project'),
    path('dashboard/',Dashboard, name='dashboard'),
    
]
