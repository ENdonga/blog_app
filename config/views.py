from django.shortcuts import render

from blogs.models import Category, Blog


def home(request):
    page_title = 'Home'
    categories = Category.objects.all()
    featured_posts = Blog.objects.filter(is_featured=True, status='published').order_by('-updated_at')
    posts = Blog.objects.filter(is_featured=False, status='published')
    context = {
        'title': page_title,
        'categories': categories,
        'featured_posts': featured_posts,
        'posts': posts,
    }
    return render(request, "home.html", context=context)
