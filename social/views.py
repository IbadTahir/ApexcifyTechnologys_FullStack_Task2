from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Count, Prefetch
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CommentForm, PostForm, ProfileForm, SignUpForm
from .models import Comment, Follow, Post


def register_view(request):
	if request.user.is_authenticated:
		return redirect("feed")

	if request.method == "POST":
		form = SignUpForm(request.POST)
		if form.is_valid():
			user = form.save(commit=False)
			user.email = form.cleaned_data["email"]
			user.save()
			user.profile.bio = form.cleaned_data.get("bio", "")
			user.profile.save()
			login(request, user)
			messages.success(request, "Welcome! Your account has been created.")
			return redirect("feed")
	else:
		form = SignUpForm()

	return render(request, "social/register.html", {"form": form})


@login_required
def feed_view(request):
	posts = (
		Post.objects.select_related("author", "author__profile")
		.prefetch_related("likes", Prefetch("comments", queryset=Comment.objects.select_related("author")))
		.annotate(comment_count=Count("comments"))
		.order_by("-created_at")
	)
	return render(
		request,
		"social/feed.html",
		{
			"posts": posts,
			"post_form": PostForm(),
			"comment_form": CommentForm(),
		},
	)


@login_required
def create_post_view(request):
	if request.method != "POST":
		return redirect("feed")

	form = PostForm(request.POST)
	if form.is_valid():
		post = form.save(commit=False)
		post.author = request.user
		post.save()
		messages.success(request, "Post published.")
	else:
		messages.error(request, "Post could not be created. Please check the content.")
	return redirect("feed")


@login_required
def add_comment_view(request, post_id):
	if request.method != "POST":
		return redirect("feed")

	post = get_object_or_404(Post, pk=post_id)
	form = CommentForm(request.POST)
	if form.is_valid():
		comment = form.save(commit=False)
		comment.post = post
		comment.author = request.user
		comment.save()
		if request.headers.get("x-requested-with") == "XMLHttpRequest":
			return JsonResponse(
				{
					"author": request.user.username,
					"content": comment.content,
					"comments_count": post.comments.count(),
				}
			)
	else:
		if request.headers.get("x-requested-with") == "XMLHttpRequest":
			return JsonResponse({"error": "Comment cannot be empty."}, status=400)
		messages.error(request, "Comment cannot be empty.")
	return redirect("feed")


@login_required
def toggle_like_view(request, post_id):
	if request.method != "POST":
		return redirect("feed")

	post = get_object_or_404(Post, pk=post_id)
	if post.likes.filter(pk=request.user.pk).exists():
		post.likes.remove(request.user)
		liked = False
	else:
		post.likes.add(request.user)
		liked = True

	if request.headers.get("x-requested-with") == "XMLHttpRequest":
		return JsonResponse({"liked": liked, "likes_count": post.likes.count()})
	return redirect(request.POST.get("next") or "feed")


@login_required
def profile_view(request, username):
	profile_user = get_object_or_404(User.objects.select_related("profile"), username=username)
	posts = profile_user.posts.prefetch_related("likes", "comments__author").all()
	is_following = Follow.objects.filter(follower=request.user, following=profile_user).exists()
	follower_count = Follow.objects.filter(following=profile_user).count()
	following_count = Follow.objects.filter(follower=profile_user).count()

	return render(
		request,
		"social/profile.html",
		{
			"profile_user": profile_user,
			"posts": posts,
			"comment_form": CommentForm(),
			"is_following": is_following,
			"follower_count": follower_count,
			"following_count": following_count,
		},
	)


@login_required
def toggle_follow_view(request, username):
	if request.method != "POST":
		return redirect("feed")

	target_user = get_object_or_404(User, username=username)
	if target_user == request.user:
		messages.error(request, "You cannot follow yourself.")
		return redirect("profile", username=username)

	relation = Follow.objects.filter(follower=request.user, following=target_user)
	if relation.exists():
		relation.delete()
	else:
		Follow.objects.create(follower=request.user, following=target_user)
	return redirect("profile", username=username)


@login_required
def edit_profile_view(request):
	profile = request.user.profile
	if request.method == "POST":
		form = ProfileForm(request.POST, instance=profile)
		if form.is_valid():
			form.save()
			messages.success(request, "Profile updated.")
			return redirect("profile", username=form.cleaned_data["username"])
	else:
		form = ProfileForm(instance=profile)

	return render(request, "social/edit_profile.html", {"form": form})
