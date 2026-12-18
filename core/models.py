"""Модели приложения core.

Вариант 8 — «Домашняя аптечка». Минимальный набор полей из таблицы раздела 9
лабораторной: name, dosage, expiry_date, quantity.
"""

from django.db import models
from django.utils import timezone


class Medicine(models.Model):
    """Лекарство в домашней аптечке."""

    name = models.CharField("Название", max_length=200)
    dosage = models.CharField("Дозировка", max_length=100)
    expiry_date = models.DateField("Годен до")
    quantity = models.PositiveIntegerField("Количество, шт.", default=1)

    class Meta:
        ordering = ["name"]
        verbose_name = "лекарство"
        verbose_name_plural = "лекарства"

    def __str__(self):
        # Именно это значение Django показывает в списках админки и в ссылках
        return f"{self.name}, {self.dosage}"

    @property
    def is_expired(self) -> bool:
        """Просрочено ли лекарство. Считается на лету, в базе не хранится."""
        return self.expiry_date < timezone.localdate()

    @property
    def days_left(self) -> int:
        """Сколько дней осталось до истечения срока. Отрицательное — просрочено."""
        return (self.expiry_date - timezone.localdate()).days
