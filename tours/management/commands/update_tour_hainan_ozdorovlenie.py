import sys

sys.stdout.reconfigure(encoding="utf-8")

from django.core.management.base import BaseCommand, CommandError

from tours.models import CatalogPage, PackageTourPage, TourGalleryImage, TourPage
from wagtail.images import get_image_model

SLUG = "wellness-tur-na-hainan"
TITLE = "Оздоровительный тур на Хайнань: отдых у моря и традиции китайской медицины"

IMAGE_TITLES = {
    "sanya_beach": "hainan-2026-sanya_beach",
    "sanya_bay": "hainan-2026-sanya_bay",
    "medicine_stall": "hainan-2026-medicine_stall",
    "herbal_smoke": "hainan-2026-herbal_smoke",
    "herbs": "hainan-2026-herbs",
    "beach_palms": "hainan-2026-beach_palms",
    "beach_resort": "hainan-2026-beach_resort",
    "hotel_pool": "hainan-2026-hotel_pool",
    "coast_church": "hainan-2026-coast_church",
    "sanya_flowers": "hainan-2026-sanya_flowers",
    "nanshan_complex": "hainan-2026-nanshan_complex",
    "tropical_lake": "hainan-2026-tropical_lake",
}

PALM_BEACH_URL = (
    "https://www.google.com/maps/search/?api=1&query="
    "Palm+Beach+Resort+%26+Spa+Sanya+Hainan"
)
SOUTH_CHINA_URL = (
    "https://www.google.com/maps/search/?api=1&query="
    "South+China+Hotel+Dadonghai+Sanya+Hainan"
)

DESCRIPTION = (
    "<p>На тропическом острове Хайнань можно совместить отдых на берегу "
    "Южно-Китайского моря с посещением медицинского центра «Феникс». Здесь "
    "бережно относятся к традициям китайской медицины и подбирают "
    "оздоровительную программу индивидуально — с учётом вашего самочувствия "
    "и рекомендаций врача.</p>"
    "<p>После консультации специалист может предложить лечебный или точечный "
    "массаж, иглорефлексотерапию, прогревания, баночный массаж и другие "
    "процедуры для расслабления и снятия напряжения. Состав программы зависит "
    "от рекомендаций врача и перечня услуг центра. Диагностика по пульсу "
    "предоставляется бесплатно, а процедуры по индивидуальной программе "
    "оплачиваются на месте.</p>"
    "<p>Время между посещениями центра можно посвятить морю: провести утро на "
    "пляже, прогуляться в тени тропических деревьев или попробовать местные "
    "фрукты. Тем, кто хочет ближе познакомиться с культурой Китая, доступны "
    "экскурсии за дополнительную плату.</p>"
)

ITINERARY = [
    {
        "day_number": "1",
        "title": "Прибытие на Хайнань",
        "description": (
            "<p>По прилёте вас встретит представитель компании. Трансфер "
            "доставит вас в выбранный отель — Palm Beach Resort или South "
            "China Hotel. Обед и ужин включены, если это предусмотрено "
            "тарифом; в остальных случаях они оплачиваются отдельно. "
            "Ночь в отеле.</p>"
        ),
        "image": "sanya_bay",
    },
    {
        "day_number": "2–8",
        "title": "Посещение центра «Феникс» и отдых у моря",
        "description": (
            "<p>После завтрака вы можете посетить медицинский центр или "
            "посвятить день отдыху. На первичной консультации врач составит "
            "индивидуальный план обследования, оздоровления и лечения. По "
            "завершении программы предусмотрена заключительная консультация.</p>"
            "<p>В свободное время можно отдохнуть на пляже или в отеле, а за "
            "дополнительную плату — отправиться на экскурсию. Обеды и ужины "
            "предоставляются согласно выбранному тарифу либо оплачиваются "
            "отдельно. Ночи в отеле.</p>"
        ),
        "image": "herbal_smoke",
    },
    {
        "day_number": "9",
        "title": "Возвращение в Москву",
        "description": (
            "<p>Завтрак в отеле, освобождение номера и трансфер в аэропорт "
            "для регистрации на международный рейс Санья — Москва. "
            "Окончание тура.</p>"
        ),
        "image": "sanya_beach",
    },
]

ACCOMMODATION = [
    {
        "name": "Palm Beach Resort & Spa Sanya Hainan",
        "type": "Санья · пляжный резорт",
        "description": (
            "Отель на побережье Саньи: удобная база для отдыха у моря и "
            "посещения медицинского центра «Феникс». Фото, панорамы и отзывы "
            "отеля — по ссылке на Google Maps."
        ),
        "image": "beach_resort",
        "url": PALM_BEACH_URL,
    },
    {
        "name": "South China Hotel Dadonghai Sanya Hainan",
        "type": "Санья · Дадунхай",
        "description": (
            "Отель в районе Дадунхай, рядом с пляжем и инфраструктурой курорта. "
            "Фото, панорамы и отзывы отеля — по ссылке на Google Maps."
        ),
        "image": "hotel_pool",
        "url": SOUTH_CHINA_URL,
    },
]

INCLUDED = [
    "Международный перелёт Москва — Санья — Москва по минимальному тарифу. "
    "Окончательная стоимость билетов уточняется при бронировании.",
    "Проживание в выбранном отеле.",
    "Питание по выбранному тарифу.",
    "Трансферы из аэропорта в отель и обратно.",
    "Диагностика по пульсу в медицинском центре «Феникс».",
]

EXCLUDED = [
    "Возможная доплата за перелёт, если на момент бронирования минимальный "
    "тариф недоступен.",
    "Лечение и процедуры, назначенные после диагностики. Оплата производится на месте.",
    "Медицинская страховка на весь срок поездки.",
    "Страховка от невыезда — по желанию.",
    "Экскурсии и дополнительные услуги отеля.",
]

WHAT_TO_BRING = [
    "Копия или фотография полного разворота загранпаспорта для каждого туриста с гражданством РФ.",
    "Для граждан других государств — документ, по которому разрешён въезд в Китай.",
    "Медицинская страховка, действующая в Китае весь срок пребывания.",
    "Действующий полис ДМС — при условии, что он покрывает Китай и даты поездки.",
]

FAQ = [
    {
        "question": "Какие документы нужны для бронирования?",
        "answer": (
            "<p>Для каждого туриста с гражданством РФ потребуется копия или "
            "фотография полного разворота загранпаспорта. Изображение должно "
            "быть чётким, без бликов и обрезанных краёв, чтобы все данные легко "
            "читались. Гражданам других государств необходимо предоставить "
            "документ, по которому им разрешён въезд в Китай. Эти требования "
            "относятся ко всем участникам бронирования.</p>"
        ),
    },
    {
        "question": "Нужна ли медицинская страховка?",
        "answer": (
            "<p>Гражданам РФ для поездки необходима медицинская страховка, "
            "действующая в Китае весь срок пребывания. Российский полис ОМС в "
            "Китае не действует. Страховку можно оформить самостоятельно или "
            "через туроператора. Если у вас уже есть полис ДМС, он подойдёт при "
            "условии, что его действие распространяется на Китай и охватывает "
            "даты поездки.</p>"
            "<p>При бронировании сообщите туроператору по электронной почте, "
            "требуется ли вам оформление страховки через него. Если вы "
            "отказываетесь от этой услуги, укажите, оформите ли полис "
            "самостоятельно или воспользуетесь действующим.</p>"
        ),
    },
    {
        "question": "Кто поможет во время путешествия?",
        "answer": (
            "<p>По вопросам во время путешествия обращайтесь к куратору или "
            "представителю компании. Контакты указаны в ваучере.</p>"
        ),
    },
    {
        "question": "Какой отель будет забронирован?",
        "answer": (
            "<p>В программе указаны Palm Beach Resort и South China Hotel — "
            "они предназначены для размещения всей группы. При необходимости "
            "туроператор может предложить другой отель равнозначной категории. "
            "Такая замена возможна в том числе в дни официальных визитов, "
            "фестивалей и выставок.</p>"
        ),
    },
    {
        "question": "Когда можно поехать?",
        "answer": (
            "<p>Даты поездки — любые, по запросу. Программа рассчитана на "
            "8 ночей; по запросу тур можно продлить до 15 ночей.</p>"
        ),
    },
]

GALLERY = [
    ("beach_palms", "Пальмы на побережье"),
    ("coast_church", "Хайнань: береговая линия"),
    ("sanya_flowers", "Тропические цветы Саньи"),
    ("nanshan_complex", "Храмовый комплекс Наньшань"),
    ("tropical_lake", "Тропическое озеро"),
]


class Command(BaseCommand):
    help = "Загружает из docx оздоровительный тур на Хайнань и обновляет страницу /catalog/hainan-ozdorovlenie/."

    def handle(self, *args, **options):
        Image = get_image_model()
        images = {}
        for key, title in IMAGE_TITLES.items():
            image = Image.objects.filter(title=title).first()
            if not image:
                raise CommandError(f"Изображение не найдено: {title}")
            images[key] = image

        if TourPage.objects.filter(slug=SLUG).exists():
            raise CommandError(f"Тур уже существует: /catalog/{SLUG}/")

        catalog = CatalogPage.objects.first()
        if not catalog:
            raise CommandError("CatalogPage не найдена")
        tour = TourPage(
            slug=SLUG,
            title=TITLE,
            location="Китай · Хайнань · Санья",
            duration="от 8 до 15 ночей",
            group_size="по запросу",
            price_from="от 3 500 $ на двоих",
        )
        catalog.add_child(instance=tour)

        tour.title = TITLE
        tour.is_pinned = True
        tour.summary = (
            "От 8 до 15 ночей · от 3 500 $ на двоих · любые даты по запросу. "
            "Отдых у Южно-Китайского моря и оздоровительная программа в "
            "медицинском центре «Феникс»."
        )
        tour.description = DESCRIPTION
        tour.highlights = [
            ("item", "Отдых у Южно-Китайского моря и традиции китайской медицины"),
            ("item", "Индивидуальная программа по рекомендациям врача"),
            ("item", "Диагностика по пульсу в центре «Феникс» — бесплатно"),
            ("item", "Массаж, иглорефлексотерапия, прогревания и банный массаж"),
            ("item", "Palm Beach Resort или South China Hotel"),
            ("item", "От 8 до 15 ночей, любые даты по запросу"),
        ]
        tour.dates_info = "Любые, по запросу"
        tour.group_size_max = 10
        tour.comfort = "Palm Beach Resort или South China Hotel"
        tour.difficulty = "Лёгкая"
        tour.country_tag = "china"
        tour.hero_images = [
            ("image", images["sanya_beach"]),
            ("image", images["sanya_bay"]),
            ("image", images["medicine_stall"]),
            ("image", images["herbal_smoke"]),
            ("image", images["herbs"]),
        ]
        tour.itinerary = [
            (
                "day",
                {
                    "day_number": day["day_number"],
                    "title": day["title"],
                    "description": day["description"],
                    "image": images[day["image"]],
                },
            )
            for day in ITINERARY
        ]
        tour.accommodation = [
            (
                "item",
                {
                    "name": item["name"],
                    "type": item["type"],
                    "description": item["description"],
                    "image": images[item["image"]],
                    "url": item["url"],
                },
            )
            for item in ACCOMMODATION
        ]
        tour.included = [("item", item) for item in INCLUDED]
        tour.excluded = [("item", item) for item in EXCLUDED]
        tour.cancel_policy = []
        tour.what_to_bring = [("item", item) for item in WHAT_TO_BRING]
        tour.faq = [
            ("item", {"question": item["question"], "answer": item["answer"]})
            for item in FAQ
        ]
        tour.force_majeure_note = (
            "При форс-мажоре (стихийные бедствия, закрытие границ) возврат — "
            "100% независимо от срока."
        )
        tour.cta_heading = "Отдохните у моря и восстановите ресурсы"
        tour.cta_button = "Обсудить тур"
        tour.seo_title = f"{TITLE} | Точка на карте"
        tour.search_description = (
            "Оздоровительный тур на Хайнань: отдых у моря, медицинский центр "
            "«Феникс», диагностика по пульсу, индивидуальная программа процедур. "
            "От 8 до 15 ночей, от 3 500 $ на двоих."
        )
        tour.save()
        TourPage.objects.filter(is_pinned=True).exclude(pk=tour.pk).update(is_pinned=False)
        PackageTourPage.objects.filter(is_pinned=True).update(is_pinned=False)

        tour.tour_dates.all().delete()
        tour.gallery_images.all().delete()
        for sort_order, (image_key, caption) in enumerate(GALLERY):
            TourGalleryImage.objects.create(
                page=tour,
                image=images[image_key],
                caption=caption,
                sort_order=sort_order,
            )

        tour.tags.clear()
        tour.tags.add("Китай", "Хайнань", "Оздорование", "Пляж")
        tour.save_revision().publish()

        self.stdout.write(self.style.SUCCESS(f"OK: {tour.title}"))
        self.stdout.write(f"Ссылка: /catalog/{SLUG}/")
