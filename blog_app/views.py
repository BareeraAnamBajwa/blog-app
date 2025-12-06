from django.shortcuts import render, get_object_or_404,redirect
from .models import Post
from .forms import PostForm 

# Create your views here.

def Post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blog_app/Post_list.html', {'posts':posts})


def post_detail (request, slug):
    post = get_object_or_404(Post, slug = slug)
    return render (request, 'blog_app/Post_detail.html',{'post':post })

# Edit view
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('Post_detail', slug=post.slug)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog_app/Post_form.html', {'form': form, 'post': post})

# Delete view
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        post.delete()
        return redirect('Post_list')
    return render(request, 'blog_app/Post_confirm_delete.html', {'post': post})
