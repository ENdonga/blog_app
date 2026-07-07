from django.contrib import auth
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect

from about.models import AboutUs
from blogs.models import Blog
from .forms import RegistrationForm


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


def register(request):
    page_title = 'Register'
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RegistrationForm()
    context = {
        'title': page_title,
        'form': form,
    }
    return render(request, "register.html", context=context)


def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = auth.authenticate(request, username=username, password=password)
            if user is not None:
                auth.login(request, user)
            return redirect('home')

    form = AuthenticationForm()
    context = {
        'form': form,
    }
    return render(request, "login.html", context=context)


def logout(request):
    auth.logout(request)
    return redirect('home')
