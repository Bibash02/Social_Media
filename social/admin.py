from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "phone", "profile_image", "bio"]
    search_fields = ["user"]
    list_filter = ["user", "phone"]

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["id", "author", "description", "created_at"]
    search_fields = ["author"]
    list_filter = ["author", "created_at"]

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "image", "video"]
    search_fields = ["user"]
    list_filter = ["user"]

@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "post", "created_at"]
    search_fields = ["user"]

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "post", "content", "created_at"]
    search_fields = ["user", "content"]
    list_filter = ["created_at"]