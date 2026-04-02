from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import models
from django.db.models import F, Q
from django.db.models.signals import post_save
from django.dispatch import receiver

User = get_user_model()


class Profile(models.Model):
	user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
	bio = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"{self.user.username}'s profile"


class Post(models.Model):
	author = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name="posts",
	)
	content = models.TextField(max_length=500)
	created_at = models.DateTimeField(auto_now_add=True)
	likes = models.ManyToManyField(
		settings.AUTH_USER_MODEL,
		related_name="liked_posts",
		blank=True,
	)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return f"Post #{self.pk} by {self.author.username}"


class Comment(models.Model):
	post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
	author = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name="comments",
	)
	content = models.TextField(max_length=300)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["created_at"]

	def __str__(self):
		return f"Comment #{self.pk} on post #{self.post_id}"


class Follow(models.Model):
	follower = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name="following_links",
	)
	following = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name="follower_links",
	)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		constraints = [
			models.UniqueConstraint(
				fields=["follower", "following"],
				name="unique_follower_following",
			),
			models.CheckConstraint(
				condition=~Q(follower=F("following")),
				name="prevent_self_follow",
			),
		]
		ordering = ["-created_at"]

	def __str__(self):
		return f"{self.follower.username} -> {self.following.username}"


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
	if created:
		Profile.objects.create(user=instance)
