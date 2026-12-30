from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import PostForm
from .models import Post

def post_list(request):
    posts = Post.objects.select_related("author").filter(is_published=True)
    return render(request, "posts/post_list.html", {"posts": posts})

@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            # Never accept the author from browser-submitted form data.
            post.author = request.user
            post.save()
            return redirect("posts:list")
    else:
        form = PostForm()
    return render(request, "posts/post_form.html", {"form": form, "page_title": "Create post"})

@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    if request.method == "POST":
        post.delete()
        return redirect("posts:list")
    return render(request, "posts/post_confirm_delete.html", {"post": post})
