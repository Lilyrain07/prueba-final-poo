"""Interacción con el usuario para el recurso posts."""

from prettytable import PrettyTable

from negocio.negocio_posts import (
    delete_post,
    get_posts,
    get_post_by_id,
    post_posts,
    update_post,
)
from presentacion.entradas_api import solicitar_entero, solicitar_texto


def _solicitar_id():
    return solicitar_entero('ID de publicación [1-100]: ', 1, 100)


def _mostrar(tabla):
    if tabla.rows:
        print(tabla)


def obtener_posts():
    _mostrar(get_posts(PrettyTable()))


def obtener_post_por_id():
    _mostrar(get_post_by_id(_solicitar_id(), PrettyTable()))


def crear_post():
    userId = solicitar_entero('ID de usuario [1-10]: ', 1, 10)
    title = solicitar_texto('Título: ')
    body = solicitar_texto('Contenido: ')
    post_posts(userId, title, body)


def actualizar_post():
    post_id = _solicitar_id()
    userId = solicitar_entero('ID de usuario [1-10]: ', 1, 10)
    title = solicitar_texto('Título: ')
    body = solicitar_texto('Contenido: ')
    update_post(post_id, userId, title, body)


def eliminar_post():
    delete_post(_solicitar_id())
