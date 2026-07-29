from django.contrib import admin
from django.contrib import admin
from .models import Post, AIAnalysis

#admin.site.register(Post)
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display=(
        'organizacao','titulo','categoria','publicado_em'
    )
    list_filter = (
        'categoria',
        )
admin.site.register(AIAnalysis)
