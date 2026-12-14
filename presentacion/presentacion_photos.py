"""Interacción con el usuario para el recurso photos."""

from prettytable import PrettyTable

from negocio.negocio_photos import (
    delete_photo,
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
)
from presentacion.entradas_api import solicitar_entero, solicitar_texto


def _solicitar_id():
    return solicitar_entero('ID de foto [1-5000]: ', 1, 5000)


def _mostrar(tabla):
    if tabla.rows:
        print(tabla)


def obtener_photos():
    _mostrar(get_photos(PrettyTable()))


def obtener_photo_por_id():
    _mostrar(get_photo_by_id(_solicitar_id(), PrettyTable()))


def crear_photo():
    albumId = solicitar_entero('ID de álbum [1-100]: ', 1, 100)
    title = solicitar_texto('Título: ')
    url = solicitar_texto('URL de la foto: ')
    thumbnailUrl = solicitar_texto('URL de la miniatura: ')
    post_photos(albumId, title, url, thumbnailUrl)


def actualizar_photo():
    photo_id = _solicitar_id()
    albumId = solicitar_entero('ID de álbum [1-100]: ', 1, 100)
    title = solicitar_texto('Título: ')
    url = solicitar_texto('URL de la foto: ')
    thumbnailUrl = solicitar_texto('URL de la miniatura: ')
    update_photo(photo_id, albumId, title, url, thumbnailUrl)


def eliminar_photo():
    delete_photo(_solicitar_id())
