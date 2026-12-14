"""Interacción con el usuario para el recurso todos."""

from prettytable import PrettyTable

from negocio.negocio_todos import (
    delete_todo,
    get_todos,
    get_todo_by_id,
    post_todos,
    update_todo,
)
from presentacion.entradas_api import solicitar_booleano, solicitar_entero, solicitar_texto


def _solicitar_id():
    return solicitar_entero('ID de tarea [1-200]: ', 1, 200)


def _mostrar(tabla):
    if tabla.rows:
        print(tabla)


def obtener_todos():
    _mostrar(get_todos(PrettyTable()))


def obtener_todo_por_id():
    _mostrar(get_todo_by_id(_solicitar_id(), PrettyTable()))


def crear_todo():
    userId = solicitar_entero('ID de usuario [1-10]: ', 1, 10)
    title = solicitar_texto('Título: ')
    completed = solicitar_booleano('¿Completada? (s/n): ')
    post_todos(userId, title, completed)


def actualizar_todo():
    todo_id = _solicitar_id()
    userId = solicitar_entero('ID de usuario [1-10]: ', 1, 10)
    title = solicitar_texto('Título: ')
    completed = solicitar_booleano('¿Completada? (s/n): ')
    update_todo(todo_id, userId, title, completed)


def eliminar_todo():
    delete_todo(_solicitar_id())
