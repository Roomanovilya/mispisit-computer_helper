from django.conf import settings


def app_info(request):
    """Название, версия и число непрочитанных уведомлений для шапки."""
    unread_events = 0
    try:
        from .models import Event

        unread_events = Event.objects.filter(status=Event.STATUS_NEW).count()
    except Exception:
        unread_events = 0

    return {
        "app_name": settings.APP_NAME,
        "app_version": settings.APP_VERSION,
        "unread_events": unread_events,
    }
