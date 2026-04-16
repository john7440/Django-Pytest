import pytest
from django.test import Client

from library.models import Book


@pytest.mark.django_db
def test_book_model():
    client = Client()
    book = Book.objects.create(author="author", title="title")
    expected_value = "author | title"
    assert str(book) == expected_value