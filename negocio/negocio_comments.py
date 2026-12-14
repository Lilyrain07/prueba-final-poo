"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import comments_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _cargar_fila(tabla, item):
    tabla.add_row([item['id'], item['postId'], item['name'], item['email'], item['body']])


def get_comments(tabla: PrettyTable):
    """Carga todos los registros en la tabla recibida y la devuelve."""
    respuesta = requests.get(comments_url, timeout=10)
    tabla.field_names = ['Id', 'Id Post', 'Nombre', 'Correo', 'Comentario']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        for item in respuesta.json():
            _cargar_fila(tabla, item)
    else:
        print(f'No se pudieron obtener los datos (HTTP {respuesta.status_code}).')
    return tabla


def get_comment_by_id(comment_id, tabla: PrettyTable):
    """Carga en la tabla el registro con el ID indicado."""
    respuesta = requests.get(f'{comments_url}/{comment_id}', timeout=10)
    tabla.field_names = ['Id', 'Id Post', 'Nombre', 'Correo', 'Comentario']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        _cargar_fila(tabla, respuesta.json())
    else:
        print(f'No se pudo obtener el ID {comment_id} (HTTP {respuesta.status_code}).')
    return tabla


def post_comments(postId, name, email, body):
    """Crea un registro de prueba."""
    datos = {
        'postId': postId,
        'name': name,
        'email': email,
        'body': body,
    }
    respuesta = requests.post(comments_url, json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro creado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo crear (HTTP {respuesta.status_code}).')


def update_comment(comment_id, postId, name, email, body):
    """Actualiza un registro existente."""
    datos = {
        'postId': postId,
        'name': name,
        'email': email,
        'body': body,
    }
    respuesta = requests.put(f'{comments_url}/{comment_id}', json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro actualizado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar (HTTP {respuesta.status_code}).')


def delete_comment(comment_id):
    """Elimina el registro indicado."""
    respuesta = requests.delete(f'{comments_url}/{comment_id}', timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro {comment_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar (HTTP {respuesta.status_code}).')
