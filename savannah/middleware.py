"""Redirect non-canonical hosts to the official website."""

from django.http import HttpResponsePermanentRedirect


class CanonicalHostMiddleware:
    """Permanently redirect visitors to the canonical HTTPS www domain."""

    canonical_url = "https://www.savannahwomentech.org"
    redirect_hosts = {
        "savannahwomentech.org",
        "savanahwomentech-hdckh8a6fhhbbraz.azurewebsites.net",
    }

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(":", 1)[0].lower().rstrip(".")
        if host in self.redirect_hosts:
            return HttpResponsePermanentRedirect(
                f"{self.canonical_url}{request.get_full_path()}"
            )
        return self.get_response(request)
