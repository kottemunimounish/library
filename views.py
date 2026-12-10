from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Book
from .forms import BookForm


def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'books/register.html', {'form': form})


def is_admin(user):
    return user.is_staff or user.is_superuser


@login_required
def dashboard(request):
    total_books = Book.objects.count()
    available_books = Book.objects.filter(available_status=True).count()
    return render(request, 'books/dashboard.html', {
        'total_books': total_books,
        'available_books': available_books
    })


@login_required
def books_list(request):
    books = Book.objects.order_by('-book_id')
    return render(request, 'books/books_list.html', {'books': books})


@login_required
def search_results(request):
    q = request.GET.get('q', '').strip()
    if not q:
        return render(request, 'books/search_results.html', {'q': q, 'books': []})

    books = Book.objects.filter(
        Q(book_name__icontains=q) |
        Q(author_name__icontains=q) |
        Q(isbn_number__icontains=q) |
        Q(book_category__icontains=q)
    ).order_by('-book_id')
    return render(request, 'books/search_results.html', {'q': q, 'books': books})


@login_required
def book_details(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/book_details.html', {'book': book})


@login_required
@user_passes_test(is_admin)
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books_list')
    else:
        form = BookForm()
    return render(request, 'books/add_book.html', {'form': form})


@login_required
@user_passes_test(is_admin)
def edit_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_details', pk=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, 'books/edit_book.html', {'form': form, 'book': book})
