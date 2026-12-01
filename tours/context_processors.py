from django.conf import settings


def site_settings(request):
    from tours.models import LegalPage, PackageTourPage, TourCategory, TourPage

    country_labels = dict(TourPage._meta.get_field("country_tag").choices)
    live_codes = set(
        TourPage.objects.live().exclude(country_tag="").values_list("country_tag", flat=True)
    ) | set(
        PackageTourPage.objects.live().exclude(country_tag="").values_list("country_tag", flat=True)
    )

    items = []
    seen = set()
    categories = TourCategory.objects.filter(tours__live=True).distinct().order_by("sort_order", "name")
    for category in categories:
        items.append((category.sort_order, category.name, category.code))
        seen.add(category.code)
    for index, (code, label) in enumerate(country_labels.items(), start=1):
        if code in live_codes and code not in seen:
            items.append((index * 10, label, code))
            seen.add(code)

    destinations = [
        {"code": code, "name": name}
        for _, name, code in sorted(items, key=lambda item: (item[0], item[1]))
    ]

    return {
        "YANDEX_METRIKA_ID": getattr(settings, "YANDEX_METRIKA_ID", ""),
        "TELEGRAM_URL": getattr(settings, "TELEGRAM_URL", "https://t.me/tochka_nakarte"),
        "legal_pages": LegalPage.objects.live().order_by("title"),
        "destinations": destinations,
    }
