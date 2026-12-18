"""Наполняет базу демонстрационными лекарствами.

Нужна, чтобы при повторном запуске не вводить записи руками.
В отчёте записи добавлены через интерфейс админки — команда лишь повторяет
тот же результат одной строкой.

    python manage.py seed_demo
"""

from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from core.models import Medicine

# (название, дозировка, через сколько дней истекает срок, количество)
MEDICINES = [
    ("Парацетамол", "500 мг, таблетки №20", 420, 2),
    ("Ибупрофен", "400 мг, таблетки №20", 260, 1),
    ("Активированный уголь", "250 мг, таблетки №10", 700, 3),
    ("Перекись водорода", "3 %, раствор 40 мл", 150, 1),
    ("Аскорбиновая кислота", "50 мг, драже №200", 18, 1),
    ("Бинт стерильный", "5 м × 10 см", -40, 4),
]


class Command(BaseCommand):
    help = "Создаёт демонстрационные записи о лекарствах (идемпотентно)"

    def handle(self, *args, **options):
        today = timezone.localdate()
        created = 0
        for name, dosage, days, quantity in MEDICINES:
            _, was_created = Medicine.objects.get_or_create(
                name=name,
                dosage=dosage,
                defaults={
                    "expiry_date": today + timedelta(days=days),
                    "quantity": quantity,
                },
            )
            created += was_created

        self.stdout.write(
            self.style.SUCCESS(
                f"Всего лекарств: {Medicine.objects.count()} (новых {created}). "
                "Срок годности считается от сегодняшнего дня, поэтому одна "
                "запись специально просрочена, а одна истекает меньше чем через месяц."
            )
        )
