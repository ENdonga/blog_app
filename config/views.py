from django.shortcuts import render

from about.models import AboutUs
from blogs.models import Blog


def home(request):
    page_title = 'Home'
    featured_posts = Blog.objects.filter(is_featured=True, status='published').order_by('-updated_at')
    posts = Blog.objects.filter(is_featured=False, status='published')
    try:
        about = AboutUs.objects.get()
    except:
        about = None

    context = {
        'title': page_title,
        'featured_posts': featured_posts,
        'posts': posts,
        'about': about,
    }
    return render(request, "home.html", context=context)
