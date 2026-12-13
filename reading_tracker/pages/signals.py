import logging
from django.contrib.auth.signals import user_login_failed, user_logged_in
from django.dispatch import receiver

logger = logging.getLogger("django")

@receiver(user_login_failed)
def failed_login(sender, credentials, request, **kwargs):
    username = credentials.get("username", "unknown")
    # ip = request.META.get("REMOTE_ADDR", "unknown") if request else "unknown"
    # logger.info("Failed login attempt for username %r from IP=%s", username, ip)

    if request and request.method == "POST":
            logger.info("Failed login attempt for username %r: %s", username, dict(request.POST))

@receiver(user_logged_in)
def successful_login(sender, request, user, **kwargs):
    # ip = request.META.get("REMOTE_ADDR", "unknown") if request else "unknown"
    # logger.info("User %r, user_id=%s logged in from IP=%s", user.username, user.id, ip)

    if request and request.method == "POST":
        logger.info("User %r logged in: %s", user.username, dict(request.POST))