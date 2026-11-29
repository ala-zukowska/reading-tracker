from django.urls import path

from .views import homePageView, bookDetailView, addBookView, deleteBookView

urlpatterns = [
    path('', homePageView, name='home'),
    path('book/', bookDetailView, name='book_detail'),
    path('book/add/', addBookView, name='book_add'),
    path('book/delete/', deleteBookView, name="book_delete")
]