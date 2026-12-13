from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Book, Author, Private_Note
from .forms import BookForm
from django.http import JsonResponse
import sqlite3
from django.conf import settings

@login_required
def homePageView(request):
    status=request.GET.get('status')
    books = Book.objects.filter(user=request.user)
    book_count = books.count()
    books_read = Book.objects.filter(user=request.user, status=3).count()
    if status != None:
        #books = Book.objects.filter(user=request.user, status=status)
        dbname = settings.DATABASES['default']['NAME']
        conn = sqlite3.connect(dbname)
        cursor = conn.cursor()
        query = "SELECT id, title, rating, status, author_id, user_id FROM pages_book WHERE user_id = " + str(request.user.id) + " AND status = " + status
        response = cursor.execute(query).fetchall()
        conn.close()
        books = []
        for r in response:
            book = Book(id=r[0], title=r[1], rating=r[2], status=r[3], author_id=r[4], user_id=r[5])
            books.append(book)
    
    return render(request, 'pages/index.html', {'books': books, 'form': BookForm(), 'book_count': book_count, 'books_read': books_read})

@login_required
def bookDetailView(request):
    #book = get_object_or_404(Book, pk=request.GET.get('bookid'), user=request.user)
    book = get_object_or_404(Book, pk=request.GET.get('bookid'))
    notes = Private_Note.objects.filter(book=book)
    return render(request, 'pages/book.html', {'book': book, 'notes': notes, 'is_editing': False})

@login_required
def editBookView(request):
    #book = get_object_or_404(Book, pk=request.GET.get('bookid'), user=request.user)
    book = get_object_or_404(Book, pk=request.GET.get('bookid'))
    notes = Private_Note.objects.filter(book=book)
    old_author = book.author
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            book = form.save(commit=False)
            author, _ = Author.objects.get_or_create(first_name=request.POST.get('author_firstname'), surname=request.POST.get('author_surname'))
            book.author = author
            book.save()
            if not Book.objects.filter(author=old_author).exists():
                old_author.delete()
        return redirect(f'/book/?bookid={book.id}')
    return render(request, 'pages/book.html', {'book': book, 'notes': notes, 'form': BookForm(instance=book), 'is_editing': True})

@login_required
def addBookView(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            author, _ = Author.objects.get_or_create(first_name=request.POST.get('author_firstname'), surname=request.POST.get('author_surname'))
            Book.objects.get_or_create(user=request.user, title=form.cleaned_data["title"], author=author, defaults={"status": form.cleaned_data["status"], "rating": form.cleaned_data["rating"]})
    return redirect('/')

@login_required
def deleteBookView(request):
    # if request.method == 'POST':
    #     book = get_object_or_404(Book, pk=request.GET.get('bookid'), user=request.user)
    #     author=book.author
    #     book.delete()
    #     if not Book.objects.filter(author=author).exists():
    #         author.delete()
    # else:
    #     return JsonResponse({"status": "rejected", "reason": "This action is not allowed"}, status=403)
    # return redirect('/')

    book = get_object_or_404(Book, pk=request.GET.get('bookid'))
    author=book.author
    book.delete()
    if not Book.objects.filter(author=author).exists():
        author.delete()
    return redirect('/')

@login_required
def addNoteView(request):
    #book = get_object_or_404(Book, pk=request.GET.get('bookid'), user=request.user)
    book = get_object_or_404(Book, pk=request.GET.get('bookid'))
    if request.method == 'POST':
        Private_Note.objects.create(book=book, text= request.POST.get('note_text'))
        return redirect(f'/book/?bookid={book.pk}')
    return render(request, 'pages/note_edit.html', {'book': book})

@login_required
def deleteNoteView(request):
    if request.method == 'POST':
        note = get_object_or_404(Private_Note, pk=request.GET.get('noteid'))
        book_id = note.book.id
        # if request.user == note.book.user:
        #     note.delete()
        # else:
        #     return JsonResponse({"status": "rejected", "reason": "You don't have access to this resource"}, status=403)
        note.delete()
    return redirect(f'/book/?bookid={book_id}')


@login_required
def editNoteView(request):
    #note = get_object_or_404(Private_Note, pk=request.GET.get('noteid'), book__user=request.user)
    note = get_object_or_404(Private_Note, pk=request.GET.get('noteid'))
    if request.method == 'POST':
        note.text = request.POST.get('note_text')
        note.save()
        return redirect(f'/book/?bookid={note.book.pk}')
    return render(request, 'pages/note_edit.html', {'note': note})