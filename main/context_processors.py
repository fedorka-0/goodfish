from main.models import SiteSettings


def site_settings(request):
    """Добавляет настройки сайта (например телефон) во все шаблоны."""
    settings_obj = SiteSettings.objects.first()
    return {'site_settings': settings_obj}
