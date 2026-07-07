from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import Blog, Category


def posts_by_category(request, category_id):
    posts = Blog.objects.filter(status='published', category=category_id)
    try:
        category = Category.objects.get(id=category_id)
    except:
        return redirect('home')
    context = {'posts': posts, 'category': category}
    return render(request, "posts_by_category.html", context=context)


def blogs(request, slug=None):
    blog = get_object_or_404(Blog, slug=slug, status='published')
    context = {'blog': blog}
    return render(request, "blogs.html", context=context)


def search(request):
    keyword = request.GET.get('keyword', '')
    if keyword:
        posts = Blog.objects.filter(Q(title__icontains=keyword) | Q(short_description__icontains=keyword) | Q(blog_body__icontains=keyword),
                                    status='published')
    else:
        posts = Blog.objects.none()
    context = {'posts': posts, 'keyword': keyword}
    return render(request, "search.html", context=context)
