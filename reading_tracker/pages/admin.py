from django.contrib import admin

from .models import Book, Author, Private_Note

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'title', 'author', 'status', 'rating')

admin.site.register(Author)
admin.site.register(Private_Note)