"""Настройка административной панели (пункт 6.3 лабораторной)."""

from django.contrib import admin
from django.utils.html import format_html

from .models import Medicine


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    # list_display — какие колонки видны в списке записей
    list_display = ("name", "dosage", "expiry_date", "quantity", "expiry_status")
    # list_filter — панель фильтров справа
    list_filter = ("expiry_date", "quantity")
    # search_fields — по этим полям работает поиск сверху
    search_fields = ("name", "dosage")
    # date_hierarchy — навигация по датам прямо над списком
    date_hierarchy = "expiry_date"
    # list_editable — количество можно править прямо в списке, не открывая запись
    list_editable = ("quantity",)
    ordering = ("name",)
    empty_value_display = "—"

    @admin.display(description="Срок годности", ordering="expiry_date")
    def expiry_status(self, medicine):
        """Цветная пометка вместо сухого «просрочено»."""
        if medicine.is_expired:
            return format_html('<b style="color:#cf222e">просрочено</b>')
        if medicine.days_left <= 30:
            return format_html('<b style="color:#bf8700">осталось {} дн.</b>', medicine.days_left)
        return format_html('<span style="color:#1a7f37">годен, {} дн.</span>', medicine.days_left)
