"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import todos_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _cargar_fila(tabla, item):
    tabla.add_row([item['id'], item['userId'], item['title'], 'Sí' if item['completed'] else 'No'])


def get_todos(tabla: PrettyTable):
    """Carga todos los registros en la tabla recibida y la devuelve."""
    respuesta = requests.get(todos_url, timeout=10)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        for item in respuesta.json():
            _cargar_fila(tabla, item)
    else:
        print(f'No se pudieron obtener los datos (HTTP {respuesta.status_code}).')
    return tabla


def get_todo_by_id(todo_id, tabla: PrettyTable):
    """Carga en la tabla el registro con el ID indicado."""
    respuesta = requests.get(f'{todos_url}/{todo_id}', timeout=10)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        _cargar_fila(tabla, respuesta.json())
    else:
        print(f'No se pudo obtener el ID {todo_id} (HTTP {respuesta.status_code}).')
    return tabla


def post_todos(userId, title, completed):
    """Crea un registro de prueba."""
    datos = {
        'userId': userId,
        'title': title,
        'completed': completed,
    }
    respuesta = requests.post(todos_url, json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro creado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo crear (HTTP {respuesta.status_code}).')


def update_todo(todo_id, userId, title, completed):
    """Actualiza un registro existente."""
    datos = {
        'userId': userId,
        'title': title,
        'completed': completed,
    }
    respuesta = requests.put(f'{todos_url}/{todo_id}', json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro actualizado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar (HTTP {respuesta.status_code}).')


def delete_todo(todo_id):
    """Elimina el registro indicado."""
    respuesta = requests.delete(f'{todos_url}/{todo_id}', timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro {todo_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar (HTTP {respuesta.status_code}).')
