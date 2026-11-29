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
    book = get_object_or_404(Book, pk=request.GET.get('bookid'))
    if request.user == book.user:
        return render(request, 'pages/book.html', {'book': book})
    return redirect('/')

@login_required
def addBookView(request):
    author, _ = Author.objects.get_or_create(first_name=request.POST.get('author_firstname'), surname=request.POST.get('author_surname'))
    Book.objects.get_or_create(user=request.user, title=request.POST.get('title'), author=author)
    return redirect('/')

@login_required
def deleteBookView(request):
    book = get_object_or_404(Book, pk=request.GET.get('bookid'))
    if request.user == book.user:
        author=book.author
        book.delete()
        if not Book.objects.filter(author=author).exists():
            author.delete()
    return redirect('/')