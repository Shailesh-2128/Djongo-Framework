from django.contrib import admin
from .models import Post, Category, Tag

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'category', 'published_at', 'updated_at')
    list_filter = ('status', 'category', 'tags')
    search_fields = ('title', 'excerpt', 'body')
    prepopulated_fields = {"slug": ("title",)}
    autocomplete_fields = ('category', 'tags')
    date_hierarchy = 'published_at'
    ordering = ('-published_at',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ('name',)            # ← required for autocomplete

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ('name',)            # ← required for autocomplete
