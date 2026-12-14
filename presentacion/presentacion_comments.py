"""Interacción con el usuario para el recurso comments."""

from prettytable import PrettyTable

from negocio.negocio_comments import (
    delete_comment,
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
)
from presentacion.entradas_api import solicitar_correo, solicitar_entero, solicitar_texto


def _solicitar_id():
    return solicitar_entero('ID de comentario [1-500]: ', 1, 500)


def _mostrar(tabla):
    if tabla.rows:
        print(tabla)


def obtener_comments():
    _mostrar(get_comments(PrettyTable()))


def obtener_comment_por_id():
    _mostrar(get_comment_by_id(_solicitar_id(), PrettyTable()))


def crear_comment():
    postId = solicitar_entero('ID de publicación [1-100]: ', 1, 100)
    name = solicitar_texto('Nombre: ')
    email = solicitar_correo()
    body = solicitar_texto('Comentario: ')
    post_comments(postId, name, email, body)


def actualizar_comment():
    comment_id = _solicitar_id()
    postId = solicitar_entero('ID de publicación [1-100]: ', 1, 100)
    name = solicitar_texto('Nombre: ')
    email = solicitar_correo()
    body = solicitar_texto('Comentario: ')
    update_comment(comment_id, postId, name, email, body)


def eliminar_comment():
    delete_comment(_solicitar_id())
