from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Book, Author, Private_Note
from django.views import generic

@login_required
def homePageView(request):
    books = Book.objects.filter(user=request.user)
    return render(request, 'pages/index.html', {'books': books})

@login_required
def bookDetailView(request):
    book = get_object_or_404(Book, pk=request.GET.get('bookid'), user=request.user)
    notes = Private_Note.objects.filter(book=book)
    return render(request, 'pages/book.html', {'book': book, 'notes': notes})

@login_required
def addBookView(request):
    author, _ = Author.objects.get_or_create(first_name=request.POST.get('author_firstname'), surname=request.POST.get('author_surname'))
    Book.objects.get_or_create(user=request.user, title=request.POST.get('title'), author=author)
    return redirect('/')

@login_required
def deleteBookView(request):
    if request.method == 'POST':
        book = get_object_or_404(Book, pk=request.GET.get('bookid'), user=request.user)
        author=book.author
        book.delete()
        if not Book.objects.filter(author=author).exists():
            author.delete()
    return redirect('/')

@login_required
def addNoteView(request):
    book = get_object_or_404(Book, pk=request.GET.get('bookid'), user=request.user)
    Private_Note.objects.create(book=book, text= request.POST.get('note_text'))
    return redirect(f'/book/?bookid={book.id}')

@login_required
def deleteNoteView(request):
    if request.method == 'POST':
        note = get_object_or_404(Private_Note, pk=request.GET.get('noteid'))
        book_id = note.book.id
        if request.user == note.book.user:
            note.delete()
    return redirect(f'/book/?bookid={book_id}')