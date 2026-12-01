import datetime

from django import forms
from django.core.exceptions import ValidationError
from django.forms import ModelForm
from django.utils.translation import gettext_lazy as _

from .models import Author, BookInstance, Genre, Language, Book

DATE_INPUT_FORMATS = ['%Y-%m-%d', '%d.%m.%Y', '%d/%m/%Y', '%m/%d/%Y']

class AuthorForm(ModelForm):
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

class GenreForm(ModelForm):
    class Meta:
        model = Genre
        fields = ['name']

class LanguageForm(ModelForm):
    class Meta:
        model = Language
        fields = ['name']

class BookInstanceForm(ModelForm):
    class Meta:
        model = BookInstance
        fields = ['book', 'imprint', 'due_back', 'borrower', 'status']
        widgets = {
            'due_back': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['due_back'].input_formats = DATE_INPUT_FORMATS

class BookForm(ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'summary', 'isbn', 'genre', 'language']