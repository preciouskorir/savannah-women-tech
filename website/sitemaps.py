"""XML sitemap for Savannah Women Tech's public pages."""

from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    """List the public, indexable pages served by the website."""

    changefreq = "monthly"
    priority = 0.7
    protocol = "https"

    def items(self):
        return (
            "home",
            "about",
            "programs",
            "programme_application",
            "events",
            "blog",
            "blog_women_ai",
            "gallery",
            "volunteer",
            "contact",
            "donate",
            "membership",
        )

    def location(self, item):
        return reverse(item)
