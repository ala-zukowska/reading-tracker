from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Book, Author
from django.views import generic

@login_required
def homePageView(request):
    books = Book.objects.filter(user=request.user)
    return render(request, 'pages/index.html', {'books': books})

@login_required
def bookDetailView(request):
    book_id = request.GET.get('bookid')
    book = get_object_or_404(Book, pk=book_id)
    return render(request, 'pages/book.html', {'book': book})

@login_required
def addBookView(request):
    author, _ = Author.objects.get_or_create(first_name=request.POST.get('author_firstname'), surname=request.POST.get('author_surname'))
    Book.objects.get_or_create(user=request.user, title=request.POST.get('title'), author=author)
    return redirect('/')