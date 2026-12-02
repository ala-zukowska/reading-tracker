from django.urls import path

from . import views

urlpatterns = [
    path('', views.homePageView, name='home'),
    path('book/', views.bookDetailView, name='book_detail'),
    path('book/add/', views.addBookView, name='book_add'),
    path('book/delete/', views.deleteBookView, name='book_delete'),
    path('book/edit/', views.editBookView, name='book_edit'),
    path('note/', views.editNoteView, name='note_edit'),
    path('note/add/', views.addNoteView, name='note_add'),
    path('note/delete/', views.deleteNoteView, name='note_delete')
]