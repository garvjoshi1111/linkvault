from django.contrib import admin

from .models import Link, Profile


class LinkInline(admin.TabularInline):
    model = Link
    extra = 1
    fields = ("title", "url", "emoji", "order", "is_active")


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("display_name", "slug", "theme", "created_at")
    prepopulated_fields = {"slug": ("display_name",)}
    inlines = [LinkInline]


@admin.register(Link)
class LinkAdmin(admin.ModelAdmin):
    list_display = ("title", "profile", "url", "order", "is_active", "created_at")
    list_filter = ("profile", "is_active")
    ordering = ("profile", "order")
