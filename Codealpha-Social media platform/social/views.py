from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Post, Follow, Profile
from .forms import RegisterForm, PostForm, CommentForm

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.get_or_create(user=user)
            login(request, user)
            return redirect("feed")
    else: form = RegisterForm()
    return render(request, "social/register.html", {"form": form})

def feed(request):
    posts = Post.objects.select_related("author").prefetch_related("likes", "comments__author").order_by("-created_at")
    return render(request, "social/feed.html", {"posts": posts, "post_form": PostForm(), "comment_form": CommentForm()})

@login_required
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "Your post was published.")
    return redirect("feed")

@login_required
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.user in post.likes.all(): post.likes.remove(request.user)
    else: post.likes.add(request.user)
    return redirect("feed")

@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post, comment.author = post, request.user
            comment.save()
    return redirect("feed")

def profile(request, username):
    person = get_object_or_404(User, username=username)
    posts = person.posts.order_by("-created_at")
    is_following = request.user.is_authenticated and Follow.objects.filter(follower=request.user, followed=person).exists()
    return render(request, "social/profile.html", {"person": person, "posts": posts, "is_following": is_following,
        "followers_count": person.followers.count(), "following_count": person.following.count()})

@login_required
def follow_user(request, username):
    person = get_object_or_404(User, username=username)
    if person != request.user:
        relation, created = Follow.objects.get_or_create(follower=request.user, followed=person)
        if not created: relation.delete()
    return redirect("profile", username=username)
