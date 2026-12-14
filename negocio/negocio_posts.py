"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import posts_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _cargar_fila(tabla, item):
    tabla.add_row([item['id'], item['userId'], item['title'], item['body']])


def get_posts(tabla: PrettyTable):
    """Carga todos los registros en la tabla recibida y la devuelve."""
    respuesta = requests.get(posts_url, timeout=10)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        for item in respuesta.json():
            _cargar_fila(tabla, item)
    else:
        print(f'No se pudieron obtener los datos (HTTP {respuesta.status_code}).')
    return tabla


def get_post_by_id(post_id, tabla: PrettyTable):
    """Carga en la tabla el registro con el ID indicado."""
    respuesta = requests.get(f'{posts_url}/{post_id}', timeout=10)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        _cargar_fila(tabla, respuesta.json())
    else:
        print(f'No se pudo obtener el ID {post_id} (HTTP {respuesta.status_code}).')
    return tabla


def post_posts(userId, title, body):
    """Crea un registro de prueba."""
    datos = {
        'userId': userId,
        'title': title,
        'body': body,
    }
    respuesta = requests.post(posts_url, json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro creado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo crear (HTTP {respuesta.status_code}).')


def update_post(post_id, userId, title, body):
    """Actualiza un registro existente."""
    datos = {
        'userId': userId,
        'title': title,
        'body': body,
    }
    respuesta = requests.put(f'{posts_url}/{post_id}', json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro actualizado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar (HTTP {respuesta.status_code}).')


def delete_post(post_id):
    """Elimina el registro indicado."""
    respuesta = requests.delete(f'{posts_url}/{post_id}', timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro {post_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar (HTTP {respuesta.status_code}).')
