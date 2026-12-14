"""Interacción con el usuario para el recurso albums."""

from prettytable import PrettyTable

from negocio.negocio_albums import (
    delete_album,
    get_albums,
    get_album_by_id,
    post_albums,
    update_album,
)
from presentacion.entradas_api import solicitar_entero, solicitar_texto


def _solicitar_id():
    return solicitar_entero('ID de álbum [1-100]: ', 1, 100)


def _mostrar(tabla):
    if tabla.rows:
        print(tabla)


def obtener_albums():
    _mostrar(get_albums(PrettyTable()))


def obtener_album_por_id():
    _mostrar(get_album_by_id(_solicitar_id(), PrettyTable()))


def crear_album():
    userId = solicitar_entero('ID de usuario [1-10]: ', 1, 10)
    title = solicitar_texto('Título: ')
    post_albums(userId, title)


def actualizar_album():
    album_id = _solicitar_id()
    userId = solicitar_entero('ID de usuario [1-10]: ', 1, 10)
    title = solicitar_texto('Título: ')
    update_album(album_id, userId, title)


def eliminar_album():
    delete_album(_solicitar_id())
