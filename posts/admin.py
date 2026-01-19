from django.contrib import admin
from posts.models import PostModel, CommentModel

@admin.register(PostModel)
class PostModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'is_published', 'created_at', 'updated_at')
    list_filter = ('is_published', 'created_at', 'updated_at')
    search_fields = ('title', 'author__username')
    ordering = ('-created_at',)

@admin.register(CommentModel)
class CommentModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'post', 'author', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'created_at')
    search_fields = ('post__title', 'author__username', 'body')
    ordering = ('-created_at',)