from django import forms

from .models import Medicine


class MedicineForm(forms.ModelForm):
    """Форма добавления лекарства (дополнительное задание, пункт 7.4)."""

    class Meta:
        model = Medicine
        fields = ["name", "dosage", "expiry_date", "quantity"]
        widgets = {
            # type="date" включает встроенный календарь браузера
            "expiry_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }

    def clean_quantity(self):
        quantity = self.cleaned_data["quantity"]
        if quantity < 1:
            raise forms.ValidationError("Количество должно быть хотя бы 1.")
        return quantity
