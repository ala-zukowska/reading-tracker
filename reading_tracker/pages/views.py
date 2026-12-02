from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Book, Author, Private_Note
from .forms import BookForm

@login_required
def homePageView(request):
    status=request.GET.get('status')
    if status == None:
        books = Book.objects.filter(user=request.user)
    else:
        books = Book.objects.filter(user=request.user, status=status)
    return render(request, 'pages/index.html', {'books': books, 'form': BookForm()})

@login_required
def bookDetailView(request):
    book = get_object_or_404(Book, pk=request.GET.get('bookid'), user=request.user)
    notes = Private_Note.objects.filter(book=book)
    return render(request, 'pages/book.html', {'book': book, 'notes': notes})

@login_required
def editBookView(request):
    book = get_object_or_404(Book, pk=request.GET.get('bookid'), user=request.user)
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
    return render(request, 'pages/book_edit.html', {'book': book, 'form': BookForm(instance=book)})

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
    if request.method == 'POST':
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

@login_required
def editNoteView(request):
    note = get_object_or_404(Private_Note, pk=request.GET.get('noteid'), book__user=request.user)
    if request.method == 'POST':
        note.text = request.POST.get('note_text')
        note.save()
        return redirect(f'/book/?bookid={note.book.pk}')
    return render(request, 'pages/note_edit.html', {'note': note})