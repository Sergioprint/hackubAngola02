from django.urls import path,include
from .import views
urlpatterns = [
    path('',views.home, name='feed'),
    #path('post/<int:post_id>/', views.post_detail_view, name='post_detail')#
]
