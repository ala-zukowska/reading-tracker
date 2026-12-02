from django.forms import ModelForm
from .models import Book

class BookStatusForm(ModelForm):
     class Meta:
          model = Book
          fields = ['status']