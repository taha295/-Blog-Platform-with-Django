from django.core.management.base import BaseCommand
from blog.models import Category, Post, Tag
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = 'Check database content'

    def handle(self, *args, **kwargs):
        # Check users
        users = User.objects.all()
        self.stdout.write(f"Users ({users.count()}):")
        for user in users:
            self.stdout.write(f"- {user.username} (role: {user.profile.role if hasattr(user, 'profile') else 'No profile'})")

        # Check categories
        categories = Category.objects.all()
        self.stdout.write(f"\nCategories ({categories.count()}):")
        for category in categories:
            self.stdout.write(f"- {category.name} (slug: {category.slug})")

        # Check tags
        tags = Tag.objects.all()
        self.stdout.write(f"\nTags ({tags.count()}):")
        for tag in tags:
            self.stdout.write(f"- {tag.name} (slug: {tag.slug})")

        # Check posts
        posts = Post.objects.all()
        self.stdout.write(f"\nPosts ({posts.count()}):")
        for post in posts:
            self.stdout.write(f"- {post.title} by {post.author.username} ({post.status})")