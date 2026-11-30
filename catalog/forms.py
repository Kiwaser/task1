import datetime

from django import forms
from django.core.exceptions import ValidationError
from django.forms import ModelForm
from django.utils.translation import gettext_lazy as _

from .models import Author, BookInstance


# Форматы, которые принимаются при вводе даты вручную.
# Порядок важен: первый используется для отображения значения в поле.
DATE_INPUT_FORMATS = ['%Y-%m-%d', '%d.%m.%Y', '%d/%m/%Y', '%m/%d/%Y']


class AuthorForm(ModelForm):
    """Форма автора с явными виджетами дат и понятными ошибками."""

    class Meta:
        model = Author
        fields = ['first_name', 'last_name', 'date_of_birth', 'date_of_death']
        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}, format='%Y-%m-%d'
            ),
            'date_of_death': forms.DateInput(
                attrs={'type': 'date'}, format='%Y-%m-%d'
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Разрешаем ввод даты в нескольких форматах, включая привычный ДД.ММ.ГГГГ.
        self.fields['date_of_birth'].input_formats = DATE_INPUT_FORMATS
        self.fields['date_of_death'].input_formats = DATE_INPUT_FORMATS

    def clean_date_of_birth(self):
        data = self.cleaned_data.get('date_of_birth')
        if data and data > datetime.date.today():
            raise ValidationError(_('Дата рождения не может быть в будущем.'))
        return data

    def clean_date_of_death(self):
        data = self.cleaned_data.get('date_of_death')
        if data and data > datetime.date.today():
            raise ValidationError(_('Дата смерти не может быть в будущем.'))
        return data


class RenewBookForm(forms.Form):
    """Обычная форма (Form) для продления книги библиотекарем."""
    renewal_date = forms.DateField(
        help_text="Enter a date between now and 4 weeks (default 3).",
        widget=forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
    )

    def clean_renewal_date(self):
        data = self.cleaned_data['renewal_date']

        if data < datetime.date.today():
            raise ValidationError(_('Invalid date - renewal in past'))

        if data > datetime.date.today() + datetime.timedelta(weeks=4):
            raise ValidationError(_('Invalid date - renewal more than 4 weeks ahead'))

        return data


class RenewBookModelForm(ModelForm):
    """Тот же функционал через ModelForm."""

    def clean_due_back(self):
        data = self.cleaned_data['due_back']

        if data < datetime.date.today():
            raise ValidationError(_('Invalid date - renewal in past'))
        if data > datetime.date.today() + datetime.timedelta(weeks=4):
            raise ValidationError(_('Invalid date - renewal more than 4 weeks ahead'))

        return data

    class Meta:
        model = BookInstance
        fields = ['due_back']
        labels = {'due_back': _('Renewal date')}
        help_texts = {'due_back': _('Enter a date between now and 4 weeks (default 3).')}
        widgets = {
            'due_back': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }