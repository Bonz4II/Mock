from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Post

def home_feed(request):
    """Display the home feed with paginated posts"""
    posts_list = Post.objects.all()
    paginator = Paginator(posts_list, 10)  # Show 10 posts per page
    
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    
    context = {
        'posts': posts,
        'page_title': 'Home Feed'
    }
    
    return render(request, 'feed/home.html', context)
