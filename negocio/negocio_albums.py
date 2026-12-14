"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import albums_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _cargar_fila(tabla, item):
    tabla.add_row([item['id'], item['userId'], item['title']])


def get_albums(tabla: PrettyTable):
    """Carga todos los registros en la tabla recibida y la devuelve."""
    respuesta = requests.get(albums_url, timeout=10)
    tabla.field_names = ['Id', 'Id Usuario', 'Título']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        for item in respuesta.json():
            _cargar_fila(tabla, item)
    else:
        print(f'No se pudieron obtener los datos (HTTP {respuesta.status_code}).')
    return tabla


def get_album_by_id(album_id, tabla: PrettyTable):
    """Carga en la tabla el registro con el ID indicado."""
    respuesta = requests.get(f'{albums_url}/{album_id}', timeout=10)
    tabla.field_names = ['Id', 'Id Usuario', 'Título']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        _cargar_fila(tabla, respuesta.json())
    else:
        print(f'No se pudo obtener el ID {album_id} (HTTP {respuesta.status_code}).')
    return tabla


def post_albums(userId, title):
    """Crea un registro de prueba."""
    datos = {
        'userId': userId,
        'title': title,
    }
    respuesta = requests.post(albums_url, json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro creado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo crear (HTTP {respuesta.status_code}).')


def update_album(album_id, userId, title):
    """Actualiza un registro existente."""
    datos = {
        'userId': userId,
        'title': title,
    }
    respuesta = requests.put(f'{albums_url}/{album_id}', json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro actualizado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar (HTTP {respuesta.status_code}).')


def delete_album(album_id):
    """Elimina el registro indicado."""
    respuesta = requests.delete(f'{albums_url}/{album_id}', timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro {album_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar (HTTP {respuesta.status_code}).')
