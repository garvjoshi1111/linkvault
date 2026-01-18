from django.shortcuts import get_object_or_404, redirect, render

from .models import Link, LinkClick, Profile


def profile(request, slug):
    p = get_object_or_404(Profile, slug=slug)
    links = p.links.filter(is_active=True)
    return render(request, "links/profile.html", {"profile": p, "links": links})


def link_redirect(request, pk):
    link = get_object_or_404(Link, pk=pk, is_active=True)
    LinkClick.objects.create(
        link=link,
        referrer=request.META.get("HTTP_REFERER", ""),
    )
    return redirect(link.url)
