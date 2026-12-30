"""Redirect the apex domain to the canonical www hostname."""

from django.http import HttpResponsePermanentRedirect


class CanonicalHostMiddleware:
    """Permanently redirect the apex domain to the HTTPS www domain."""

    apex_domain = "savannahwomentech.org"
    canonical_url = "https://www.savannahwomentech.org"

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(":", 1)[0].lower().rstrip(".")
        if host == self.apex_domain:
            return HttpResponsePermanentRedirect(
                f"{self.canonical_url}{request.get_full_path()}"
            )
        return self.get_response(request)
