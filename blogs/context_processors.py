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


def get_about_details(request):
    about_details = {
        'heading': 'About Us',
        'description': '''
            Lorem ipsum is a dummy or placeholder text commonly used in graphic design, publishing, and web development. 
            It is typically a corrupted version of De finibus bonorum et malorum, a 1st-century BC text by the Roman statesman and philosopher Cicero, 
            with words altered, added, and removed to make it nonsensical and improper Latin. The first two words are the truncation of dolorem ipsum. 
            Lorem ipsum's purpose is to permit a page layout to be designed, independently of the copy that will subsequently populate it, or to demonstrate 
            various fonts of a typeface without meaningful text that could be distracting. Versions of the Lorem ipsum text have been used in typesetting 
            since the late 1960s, when Letraset transfer sheets containing the placeholder text popularized it
        '''
    }
    return dict(about_details=about_details)
