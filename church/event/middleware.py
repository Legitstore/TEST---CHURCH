# middleware.py
from .models import VisitorLog

# def get_client_ip(request):
#     """Get client IP address from headers or META."""
#     x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
#     if x_forwarded_for:
#         ip = x_forwarded_for.split(',')[0].strip()
#     else:
#         ip = request.META.get('REMOTE_ADDR')
#     return ip

# class VisitorLoggingMiddleware:
#     def __init__(self, get_response):
#         self.get_response = get_response

#     def __call__(self, request):
#         response = self.get_response(request)

#         # Avoid logging static files, admin, or AJAX
#         if request.path.startswith('/static/') or request.path.startswith('/admin/') or request.headers.get('x-requested-with') == 'XMLHttpRequest':
#             return response

#         ip = get_client_ip(request)
#         path = request.path
#         user = request.user if request.user.is_authenticated else None

#         VisitorLog.objects.create(ip=ip, path=path, user=user)

#         return response



def get_client_ip(request):
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0].strip()
    else:
        ip = request.META.get("REMOTE_ADDR")
    return ip

class UniqueVisitorMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # Skip admin and static files
        if request.path.startswith('/admin/') or request.path.startswith('/static/'):
            return response

        ip = get_client_ip(request)

        # Check if IP has already been logged this session
        ip_session_key = f"visited_ip_{ip}"
        if not request.session.get(ip_session_key):
            VisitorLog.objects.create(
                ip=ip,
                path=request.path,
                user=request.user if request.user.is_authenticated else None
            )
            request.session[ip_session_key] = True

        return response

