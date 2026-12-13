from django.forms import ModelForm, TextInput, Select, NumberInput
from .models import Book

class BookForm(ModelForm):
     class Meta:
          model = Book
          fields = ['title', 'status', 'rating']
          widgets = {
            'title': TextInput(attrs={'form': 'book-edit-form'}),
            'status': Select(attrs={'form': 'book-edit-form'}),
            'rating': NumberInput(attrs={'form': 'book-edit-form'}),
        }