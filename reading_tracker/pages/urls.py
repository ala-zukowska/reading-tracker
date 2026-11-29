from django.urls import path

from .views import homePageView, bookDetailView, addBookView

urlpatterns = [
    path('', homePageView, name='home'),
    path('book/', bookDetailView, name='book_detail'),
    path('book/add/', addBookView, name='book_add')
]