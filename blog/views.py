from django.views.generic import ListView, DetailView
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Post, Category, Tag

class PostListView(ListView):
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        return Post.objects.filter(status=Post.PUBLISHED).select_related('category').prefetch_related('tags').order_by('-published_at', '-created_at')

class PostDetailView(DetailView):
    template_name = 'blog/post_details.html'
    context_object_name = 'post'
    queryset = Post.objects.select_related('category').prefetch_related('tags').filter(status=Post.PUBLISHED)


class CategoryView(PostListView):
    def get_queryset(self):
        cat = get_object_or_404(Category, slug=self.kwargs['slug'])
        return Post.objects.filter(status=Post.PUBLISHED, category=cat).select_related('category').prefetch_related('tags')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['category'] = get_object_or_404(Category, slug=self.kwargs['slug'])
        return ctx

class TagView(PostListView):
    def get_queryset(self):
        tag = get_object_or_404(Tag, slug=self.kwargs['slug'])
        return Post.objects.filter(status=Post.PUBLISHED, tags=tag).select_related('category').prefetch_related('tags')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['tag'] = get_object_or_404(Tag, slug=self.kwargs['slug'])
        return ctx

class SearchView(PostListView):
    def get_queryset(self):
        q = self.request.GET.get('q', '').strip()
        base = Post.objects.filter(status=Post.PUBLISHED)
        if not q:
            return base.none()
        return base.filter(Q(title__icontains=q) | Q(excerpt__icontains=q) | Q(body__icontains=q))
