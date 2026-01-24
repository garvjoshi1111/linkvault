from django.contrib import admin
from django.db.models import Count

from .models import Link, LinkClick, Profile


class LinkInline(admin.TabularInline):
    model = Link
    extra = 1
    fields = ("title", "url", "emoji", "order", "is_active")
    ordering = ("order",)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("display_name", "slug", "theme", "created_at")
    prepopulated_fields = {"slug": ("display_name",)}
    inlines = [LinkInline]


@admin.register(Link)
class LinkAdmin(admin.ModelAdmin):
    list_display = ("title", "profile", "url", "order", "is_active", "click_count", "created_at")
    list_filter = ("profile", "is_active")
    ordering = ("profile", "order")

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_click_count=Count("clicks"))

    @admin.display(description="Clicks", ordering="_click_count")
    def click_count(self, obj):
        return obj._click_count


@admin.register(LinkClick)
class LinkClickAdmin(admin.ModelAdmin):
    list_display = ("link", "clicked_at", "referrer")
    list_filter = ("link__profile",)
    readonly_fields = ("link", "clicked_at", "referrer")
