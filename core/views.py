"""Представления приложения core.

Пункт 5.2 — приветствие, пункт 7.2 — список, пункт 7.3 — карточка объекта,
пункт 7.4 — форма добавления (дополнительное задание).
"""

from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView

from .forms import MedicineForm
from .models import Medicine


def home(request):
    """Главная страница.

    В пункте 5.2 лабораторной эта view возвращала HttpResponse("Hello, Django!").
    На шаге 7.5 страница переехала в шаблон: иначе к ней не подключить общий CSS
    и меню. Текст «Hello, Django!» на странице сохранён.
    """
    medicines = Medicine.objects.all()
    context = {
        "total": len(medicines),
        "expired": sum(1 for medicine in medicines if medicine.is_expired),
    }
    return render(request, "core/home.html", context)


class MedicineListView(ListView):
    """Список всех лекарств (пункт 7.2)."""

    model = Medicine
    template_name = "core/medicine_list.html"
    context_object_name = "medicines"
    paginate_by = 12


class MedicineDetailView(DetailView):
    """Страница одного лекарства (пункт 7.3)."""

    model = Medicine
    template_name = "core/medicine_detail.html"
    context_object_name = "medicine"


class MedicineCreateView(CreateView):
    """Добавление лекарства через форму на сайте (пункт 7.4)."""

    model = Medicine
    form_class = MedicineForm
    template_name = "core/medicine_form.html"
    success_url = reverse_lazy("medicine-list")
