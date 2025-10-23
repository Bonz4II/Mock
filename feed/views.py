from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
import json
from .models import Post
from .forms import PostForm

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

@csrf_exempt
@require_POST
def like_post(request, post_id):
    """Handle post likes via AJAX"""
    try:
        post = get_object_or_404(Post, id=post_id)
        post.likes += 1
        post.save()
        
        return JsonResponse({
            'success': True,
            'likes': post.likes
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=400)

def create_post(request):
    """Create a new post"""
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            # For demo purposes, assign to a random user if not authenticated
            if request.user.is_authenticated:
                post.author = request.user
            else:
                # Get a random user for demo purposes
                post.author = User.objects.first()
            post.save()
            messages.success(request, 'Your post has been created successfully!')
            return redirect('feed:home')
    else:
        form = PostForm()
    
    context = {
        'form': form,
        'page_title': 'Create Post'
    }
    return render(request, 'feed/create_post.html', context)

def user_profile(request, username):
    """Display user profile with their posts"""
    user = get_object_or_404(User, username=username)
    posts_list = Post.objects.filter(author=user)
    paginator = Paginator(posts_list, 10)
    
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    
    context = {
        'profile_user': user,
        'posts': posts,
        'page_title': f"{user.get_full_name() or user.username}'s Profile"
    }
    return render(request, 'feed/user_profile.html', context)
