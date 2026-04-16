from django.test import Client

import pytest
from django.urls import reverse

from library.models import Book
from pytest_django.asserts import assertTemplateUsed


@pytest.mark.django_db
def test_book_infos_view():
    #Crée un client de test. Ce client se comportera comme un navigateur simplifié.
    # Notez que vous n’avez pas besoin de lancer le serveur de Django avec ce client de test.
    client = Client()
    Book.objects.create(author = "Jules Verne", title = '20 milles lieues sous les mers')
    path = reverse('infos', kwargs={'pk': 1})
    #Fait une requête sur l’URL récupérée grâce à la fonction  reverse()
    response = client.get(path)
    #Décode la réponse HTML renvoyée par la vue
    content = response.content.decode()
    expected_content = "<p>Jules Verne | 20 milles lieues sous les mers</p>"

    assert content == expected_content
    assert response.status_code == 200
    #Vérifie que le gabarit du nom indiqué a été utilisé pour produire la réponse
    assertTemplateUsed(response, 'book_infos.html')