from .models import Category


def get_categories(request):
    categories = Category.objects.all()
    return dict(categories=categories)


def get_social_links(request):
    social_links = [
        {
            'name': 'GitHub',
            'url': 'https://www.github.com/',
        },
        {
            'name': 'Twitter',
            'url': 'https://twitter.com/',
        },
        {
            'name': 'YouTube',
            'url': 'https://www.youtube.com/',
        }
    ]
    return dict(social_links=social_links)
