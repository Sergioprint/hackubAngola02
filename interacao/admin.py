from django.contrib import admin
from .models import Like,Comment,Favorite,Share
# Register your models here.

admin.site.register(Like)
admin.site.register(Comment)
#admin.site.register(Share)

@admin.register(Share)
class ShareAdmin(admin.ModelAdmin):
    list_display=(
        'user','created_at'
    )