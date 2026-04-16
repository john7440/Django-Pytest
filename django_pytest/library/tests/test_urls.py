import pytest
from django.urls import reverse,resolve

from library.models import Book


@pytest.mark.django_db
def test_book_infos_urls():
    Book.objects.create(author='Jules Verne', title='20 milles lieues sous les mers')
    #Génère l’URL à l’aide du nom de la vue passé en paramètre
    path = reverse("infos", kwargs= {'pk':1})
    #Vérifie si l’URL est correcte
    assert path =="/1"
    #Vérifie si le nom de la vue est correct et que l’URL correspond bien au nom de la vue
    assert resolve(path).view_name == "infos"