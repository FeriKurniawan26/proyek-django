from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
<<<<<<< HEAD
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm, CommentForm


def post_list(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
=======
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm


def post_list(request):
    posts = Post.objects.filter(
        published_date__lte=timezone.now()
    ).order_by('published_date')
>>>>>>> 4481dc479c561b3b35411854b4ba44ce2c7c6ac5
    return render(request, 'blog/post_list.html', {'posts': posts})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})


@login_required
def post_new(request):
    if request.method == "POST":
<<<<<<< HEAD
        form = PostForm(request.POST)
=======
        form = PostForm(request.POST, request.FILES)
>>>>>>> 4481dc479c561b3b35411854b4ba44ce2c7c6ac5
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog/post_edit.html', {'form': form})


@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
<<<<<<< HEAD
        form = PostForm(request.POST, instance=post)
=======
        form = PostForm(request.POST, request.FILES, instance=post)
>>>>>>> 4481dc479c561b3b35411854b4ba44ce2c7c6ac5
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
<<<<<<< HEAD
    return render(request, 'blog/post_edit.html', {'form': form})


def custom_logout(request):
    logout(request)
    return redirect('/')


def add_comment_to_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = CommentForm()
    return render(request, 'blog/add_comment_to_post.html', {'form': form})
=======
    return render(request, 'blog/post_edit.html', {'form': form})
>>>>>>> 4481dc479c561b3b35411854b4ba44ce2c7c6ac5
