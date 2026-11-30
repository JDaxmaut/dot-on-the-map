import sys

sys.stdout.reconfigure(encoding="utf-8")

from django.core.management.base import BaseCommand, CommandError

from tours.models import CatalogPage, TourCategory, TourGalleryImage, TourPage
from wagtail.images import get_image_model

SLUG = "hainan-boao-lecheng"
TITLE = "Оздоровление в медицинском кластере «Боао Лечэн»"
CATEGORY_CODE = "wellness"
CATEGORY_NAME = "Оздоровление"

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

BOAO_HOTEL_URL = (
    "https://www.google.com/maps/search/?api=1&query="
    "Boao+Huafengshijia+Hotel+Hainan"
)

DESCRIPTION = (
    "<p>«Боао Лечэн» (Boao Lecheng International Medical Tourism Pilot Zone) — "
    "международная зона медицинского туризма рядом с курортным городом Боао. "
    "Она создана по решению Госсовета КНР в 2013 году. С 2020 года в зоне "
    "действует специальное законодательство, регулирующее в том числе "
    "клиническое применение клеточных технологий и тканевой инженерии.</p>"
    "<p>Клиники кластера специализируются на комплексной диагностике, "
    "офтальмологии, стоматологии, репродуктивной медицине и реабилитации. "
    "Здесь предлагают программы при заболеваниях суставов и нервной системы, "
    "восстановление после травм и инсульта. Медицинские центры расположены "
    "среди тропических садов и водоёмов, недалеко от курортов побережья.</p>"
    "<p>За четыре дня на Хайнане вы пройдёте диагностику по 150 показателям "
    "и обсудите результаты с врачом на русском языке. Между консультациями "
    "предусмотрен свободный день для отдыха на острове.</p>"
)

ITINERARY = [
    {
        "day_number": "1",
        "title": "Прибытие и первичная консультация",
        "description": (
            "<p>Вылет — накануне; детали рейса уточняются при бронировании. "
            "В аэропорту Хайнаня вас встретит представитель компании. "
            "Индивидуальный трансфер доставит вас в Boao Huafengshijia Hotel "
            "или другой отель аналогичной категории. Первичная консультация "
            "пройдёт на русском языке. Обследования и сдача анализов проводятся "
            "по назначению врача; расписание согласуется до прилёта.</p>"
        ),
        "image": "sanya_bay",
    },
    {
        "day_number": "2",
        "title": "Отдых на острове",
        "description": (
            "<p>После завтрака — свободный день на Хайнане. Его можно посвятить "
            "прогулкам или отдыху на побережье.</p>"
        ),
        "image": "sanya_beach",
    },
    {
        "day_number": "3",
        "title": "Результаты диагностики",
        "description": (
            "<p>После завтрака — заключительная консультация. Врач разберёт с "
            "вами результаты обследования на русском языке и при необходимости "
            "подготовит письменный план лечения также на русском языке.</p>"
        ),
        "image": "medicine_stall",
    },
    {
        "day_number": "4",
        "title": "Завершение тура",
        "description": (
            "<p>Завтрак, освобождение номера и индивидуальный трансфер в "
            "аэропорт. Детали обратного рейса уточняются при бронировании.</p>"
        ),
        "image": "hotel_pool",
    },
]

ACCOMMODATION = [
    {
        "name": "Boao Huafengshijia Hotel",
        "type": "Боао · отель 5★",
        "description": (
            "Отель в медицинском кластере «Боао Лечэн» или другой отель "
            "аналогичной категории. Фото, панорамы и отзывы отеля — по ссылке "
            "на Google Maps."
        ),
        "image": "hotel_pool",
        "url": BOAO_HOTEL_URL,
    },
]

INCLUDED = [
    "Индивидуальные трансферы из аэропорта в отель и обратно.",
    "Три ночи в выбранном отеле категории 5★ при двухместном размещении.",
    "Питание по выбранному тарифу.",
    "Диагностика по 150 показателям и сопровождение при обследованиях и сдаче анализов.",
    "Первичная и заключительная консультации врача на русском языке.",
    "План лечения на русском языке — при необходимости.",
]

EXCLUDED = [
    "Международный авиаперелёт: варианты рейсов подбираются при бронировании.",
    "Лечение, рекомендованное по итогам диагностики, — оплачивается на месте.",
    "Медицинская страховка — обязательна по условиям тура.",
    "Страховка от невыезда — по желанию.",
    "Обеды и ужины, если они не предусмотрены выбранным тарифом.",
]

WHAT_TO_BRING = [
    "Копия или фотография полного разворота загранпаспорта для каждого туриста с гражданством РФ.",
    "Для граждан других государств — документ, по которому разрешён въезд в Китай.",
    "Медицинская страховка, действующая в Китае весь срок пребывания.",
]

FAQ = [
    {
        "question": "Что входит в диагностику?",
        "answer": (
            "<p>Программа включает диагностику по 150 показателям, сопровождение "
            "при обследованиях и сдаче анализов, а также первичную и "
            "заключительную консультации врача на русском языке.</p>"
        ),
    },
    {
        "question": "На каком языке проходят консультации?",
        "answer": (
            "<p>Первичная и заключительная консультации проходят на русском "
            "языке. При необходимости врач подготовит письменный план лечения "
            "также на русском языке.</p>"
        ),
    },
    {
        "question": "Можно ли согласовать профильного специалиста?",
        "answer": (
            "<p>Сообщите до бронирования, какой приём или обследование вам "
            "нужны. Мы уточним, какая клиника сможет вас принять и какие услуги "
            "можно согласовать заранее, проверим наличие переводчика на приёме, "
            "сроки готовности результатов и язык заключения.</p>"
        ),
    },
    {
        "question": "Что оплачивается отдельно?",
        "answer": (
            "<p>Отдельно оплачиваются международный авиаперелёт, лечение по "
            "итогам диагностики, медицинская страховка, страховка от невыезда "
            "по желанию, а также обеды и ужины, если они не предусмотрены "
            "выбранным тарифом.</p>"
        ),
    },
    {
        "question": "Какой отель будет забронирован?",
        "answer": (
            "<p>В программе указан Boao Huafengshijia Hotel. При необходимости "
            "туроператор может предложить другой отель аналогичной категории.</p>"
        ),
    },
]

GALLERY = [
    ("beach_resort", "Курорт на побережье Хайнаня"),
    ("hotel_pool", "Отель 5★ в Боао"),
    ("sanya_bay", "Бухта Санья"),
    ("tropical_lake", "Тропическая территория кластера"),
    ("beach_palms", "Пальмы на побережье"),
]


class Command(BaseCommand):
    help = "Создаёт оздоровительный тур в кластере «Боао Лечэн» и категорию wellness."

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

        wellness, _ = TourCategory.objects.update_or_create(
            code=CATEGORY_CODE,
            defaults={"name": CATEGORY_NAME, "sort_order": 70},
        )

        tour = TourPage(
            slug=SLUG,
            title=TITLE,
            location="Китай · Хайнань · Боао",
            duration="4 дня / 3 ночи",
            group_size="Индивидуально",
            price_from="от 2 333 $ на двоих",
        )
        catalog.add_child(instance=tour)

        tour.summary = (
            "4 дня / 3 ночи · от 2 333 $ на двоих · отель 5★. Диагностика по "
            "150 показателям и консультации врача на русском языке в кластере "
            "«Боао Лечэн»."
        )
        tour.description = DESCRIPTION
        tour.highlights = [
            ("item", "Диагностика по 150 показателям"),
            ("item", "Консультации врача на русском языке"),
            ("item", "Медицинский кластер «Боао Лечэн»"),
            ("item", "Отель 5★ и индивидуальные трансферы"),
            ("item", "Свободный день на Хайнане"),
            ("item", "4 дня / 3 ночи"),
        ]
        tour.dates_info = "Любые, по запросу"
        tour.group_size_max = 2
        tour.comfort = "Отель 5★"
        tour.difficulty = "Лёгкая"
        tour.country_tag = "china"
        tour.hero_images = [
            ("image", images["beach_resort"]),
            ("image", images["hotel_pool"]),
            ("image", images["sanya_bay"]),
            ("image", images["tropical_lake"]),
            ("image", images["beach_palms"]),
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
        tour.cta_heading = "Пройдите диагностику и отдохните на Хайнане"
        tour.cta_button = "Обсудить тур"
        tour.seo_title = f"{TITLE} | Точка на карте"
        tour.search_description = (
            "Оздоровительный тур в медицинский кластер «Боао Лечэн» на Хайнане: "
            "диагностика по 150 показателям, консультации врача на русском "
            "языке, отель 5★. 4 дня / 3 ночи, от 2 333 $ на двоих."
        )
        tour.save()

        tour.categories.add(wellness)
        for existing in TourPage.objects.filter(slug__in=("hainan-ozdorovlenie", "wellness-tur-na-hainan")):
            existing.categories.add(wellness)

        for sort_order, (image_key, caption) in enumerate(GALLERY):
            TourGalleryImage.objects.create(
                page=tour,
                image=images[image_key],
                caption=caption,
                sort_order=sort_order,
            )

        tour.tags.add("Китай", "Хайнань", "Оздоровление", "Боао", "Медицина")
        tour.save_revision().publish()

        self.stdout.write(self.style.SUCCESS(f"OK: {tour.title}"))
        self.stdout.write(f"Ссылка: /catalog/{SLUG}/")
        self.stdout.write(f"Категория: {wellness.name} ({wellness.code})")
