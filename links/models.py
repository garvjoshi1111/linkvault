from django.db import models


class Profile(models.Model):
    THEME_CHOICES = [("light", "Light"), ("dark", "Dark")]

    slug = models.SlugField(unique=True)
    display_name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    avatar_url = models.URLField(blank=True)
    theme = models.CharField(max_length=20, choices=THEME_CHOICES, default="light")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.display_name


class Link(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="links")
    title = models.CharField(max_length=100)
    url = models.URLField()
    emoji = models.CharField(max_length=10, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "created_at"]

    def __str__(self):
        return f"{self.title} ({self.profile})"


class LinkClick(models.Model):
    link = models.ForeignKey(Link, on_delete=models.CASCADE, related_name="clicks")
    clicked_at = models.DateTimeField(auto_now_add=True)
    referrer = models.URLField(blank=True)

    class Meta:
        ordering = ["-clicked_at"]

    def __str__(self):
        return f"Click on '{self.link.title}' at {self.clicked_at:%Y-%m-%d %H:%M}"
