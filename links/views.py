from django.shortcuts import get_object_or_404, render

from .models import Profile


def profile(request, slug):
    p = get_object_or_404(Profile, slug=slug)
    links = p.links.filter(is_active=True)
    return render(request, "links/profile.html", {"profile": p, "links": links})
