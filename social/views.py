from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .forms import *
from .models import *
from django.db.models import Q

# ----------------- AUTH ----------------- #
def signup(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Password do not match!")
            return redirect('signup')

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already exists!")
            return redirect('signup')

        user = User.objects.create_user(
            username=email, email=email, password=password, first_name=fullname
        )
        user.save()
        messages.success(request, "Account created Successfully.")
        return redirect('signin')
    return render(request, 'signup.html')


def signin(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user_obj = User.objects.get(email = email)
            user = authenticate(request, username = user_obj.username, password = password)
        except User.DoesNotExist:
            user = None

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome {user.username}")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid email or password!")
            return redirect('signin')
    return render(request, 'signin.html')


def signout(request):
    logout(request)
    messages.success(request, "Logout successfully.")
    return redirect('signin')


# ----------------- DASHBOARD ----------------- #
@login_required(login_url='signin')
def dashboard(request):
    posts = Post.objects.all().order_by('-created_at')   # newest first
    stories = Story.objects.all().order_by('-created_at')
    users = User.objects.exclude(id = request.user.id)

    following = Follow.objects.filter(follower = request.user).values_list('following_id', flat=True)

    context = {
        'posts': posts,
        'stories': stories,
        'post_form': PostForm(),
        'story_form': StoryForm(),
        'users': users,
        'following': following
    }
    return render(request, 'dashboard.html', context)


# ----------------- POST ----------------- #
@login_required
def upload_post(request):
    if request.method == "POST":
        post_form = PostForm(request.POST, request.FILES)
        if post_form.is_valid():
            post = post_form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "Post uploaded successfully.")
    return redirect('dashboard')


@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()  # Unlike
    return redirect('dashboard')


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
            messages.success(request, "Comment added.")
    return redirect('dashboard')


# ----------------- STORY ----------------- #
@login_required
def upload_story(request):
    if request.method == "POST":
        story_form = StoryForm(request.POST, request.FILES)
        if story_form.is_valid():
            story = story_form.save(commit=False)
            story.user = request.user
            story.save()
            messages.success(request, "Story uploaded successfully.")
    return redirect("dashboard")

@login_required
def user_settings(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        user = request.user

        if fullname:
            user.first_name = fullname

        if new_password:
            if new_password == confirm_password:
                user.set_password(new_password)
            else:
                messages.error(request, "Passwords do not match!")
                return redirect("update_settings")

        user.save()
        messages.success(request, "Settings updated successfully.")
        return redirect("dashboard")

    return render(request, "settings.html")

@login_required
def profile(request):
    user = request.user
        
    return render(request, "profile.html", {"user": user})

@login_required
def user_profile(request, user_id):
    user = get_object_or_404(User, id = user_id)
    follower_count = Follow.objects.filter(following = user).count()
    following_count = Follow.objects.filter(follower = user).count()

    context = {
        'user': user,
        'follower_count': follower_count,
        'following_count': following_count
    }
    return render(request, "profile.html", context)

@login_required
def follow(request, user_id):
    target_user = get_object_or_404(User, id = user_id)

    if target_user == request.user:
        messages.error(request, "You cannot followe your self.")
        return redirect('dashboard')
    
    follow, created = Follow.objects.get_or_create(follower = request.user, following = target_user)

    if not created:
        follow.delete()
        messages.success(request, f"Unfollowed successfully to {target_user.username}")
    else:
        messages.success(request, f"You are not following to {target_user.username}")
    
    return redirect('dashboard')

@login_required
def search(request):
    query = request.GET.get('q')
    results = []

    if query:
        # Search by username or firstname or lastname
        results = User.objects.filter(
            Q(username__icontains = query) |
            Q(first_name__icontains = query) |
            Q(last_name__icontains = query)
        ).exclude(id=request.user.id)
    return render(request, "search.html", {'results': results, 'query': query})