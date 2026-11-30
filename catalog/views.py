from django.shortcuts import render

from .models import Book, Author, BookInstance, Genre


def index(request):
    """Функция отображения для домашней страницы сайта."""
    num_books = Book.objects.all().count()
    num_instances = BookInstance.objects.all().count()
    num_instances_available = BookInstance.objects.filter(status__exact='a').count()
    num_authors = Author.objects.count()

    num_genres = Genre.objects.count()
    search_word = 'war'
    num_books_with_word = Book.objects.filter(title__icontains=search_word).count()

    num_visits = request.session.get('num_visits', 0)
    request.session['num_visits'] = num_visits+1

    return render(
        request,
        'index.html',
        context={
            'num_books': num_books,
            'num_instances': num_instances,
            'num_instances_available': num_instances_available,
            'num_authors': num_authors,
            'num_genres': num_genres,
            'search_word': search_word,
            'num_books_with_word': num_books_with_word,
            'num_visits': num_visits,
        },
    )
