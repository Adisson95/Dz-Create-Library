from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.contrib.auth import login, authenticate, logout
from .forms import UserRegister, LoginForm
from .models import User, Books, Ownership

def main(request):
    users = User.objects.all() 
    return render(request, 'LibraryProject/main.html', {'users': users})

def book_filter_list(request):
    all_books = Books.objects.all()
    available_books = [book for book in all_books if book.is_available()]
    return render(request, 'LibraryProject/book-filter-list.html', {'books': available_books})

@login_required
def take_book(request):
    if request.method == 'POST':
        book_id = request.POST.get('book_id')
        book = get_object_or_404(Books, id=book_id)

        if not book.is_available():
            messages.error(request, f'Книга "{book.name}" сейчас недоступна.')
        else:
            Ownership.objects.create(user=request.user, book=book)
            messages.success(request, f'Вы успешно взяли книгу "{book.name}".')
        return redirect('books-catalog')
    return redirect('books-catalog')

@login_required
def return_book(request, book_id):
    book = get_object_or_404(Books, id=book_id)
    ownership = get_object_or_404(Ownership, user=request.user, book=book, end_date__isnull=True)
    ownership.end_date = timezone.now()
    ownership.save()
    messages.success(request, f'Книга "{book.name}" успешно возвращена.')
    return redirect('profile') 

def book_detail(request, book_id):
    book = get_object_or_404(Books, id=book_id)
    return render(request, 'LibraryProject/book_detail.html', {'book': book})

def books_catalog_view(request):
    books = Books.objects.all()
    return render(request, 'LibraryProject/books-catalog.html', {'books': books})

@login_required(login_url='/register/')
def profile_view(request):
    ownerships = Ownership.objects.filter(user=request.user).order_by('-start_date')
    return render(request, 'LibraryProject/profile.html', {'ownerships': ownerships})
    
def register_view(request):
    if request.method == 'POST':
        form =UserRegister(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)          
            return redirect('home')     
    else:
        form = UserRegister()
    return render(request, 'LibraryProject/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)     
                return redirect('home')
            else:
                form.add_error(None, "Invalid username or password")
    else:
        form = LoginForm()  
    return render(request, 'LibraryProject/login.html', {'form': form})

def logout_view(request):
    if request.user.is_authenticated:
        logout(request)
        return redirect('register')  
    else:
        return redirect('register')