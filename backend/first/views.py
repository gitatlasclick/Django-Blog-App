from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, Http404
from .models import Post

def index(request):
    total_posts = Post.objects.count() 
    context = {
        'total_posts': total_posts,
    }
    return render(request, 'first/index.html', context)

def post_list(request):

    posts = Post.objects.all().order_by('-created_at')
    context = {
        'posts': posts,
    }
    return render(request, 'first/post_list.html', context)

def post_detail(request, post_id):

    post = get_object_or_404(Post, id=post_id)
    context = {
        'post': post,
    }
    return render(request, 'first/post_detail.html', context)

def show_page(request, page_number):
    import os
    from django.conf import settings
    
    file_path = os.path.join(os.path.dirname(settings.BASE_DIR), 'frontend', 'pages', f'{page_number}.html')
    
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return HttpResponse(content)
        except Exception as e:
            return HttpResponse(f"Error: {e}", status=500)
    else:
        raise Http404(f"Page {page_number} NOT found")

def about(request):
    
    return render(request, 'first/about.html')