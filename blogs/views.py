from django.shortcuts import render, redirect

from .models import Blog, Category


def posts_by_category(request, category_id):
    posts = Blog.objects.filter(status='published', category=category_id)
    try:
        category = Category.objects.get(id=category_id)
    except:
        return redirect('home')
    context = {'posts': posts, 'category': category}
    return render(request, "posts_by_category.html", context=context)
