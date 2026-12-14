"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import photos_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _cargar_fila(tabla, item):
    tabla.add_row([item['id'], item['albumId'], item['title'], item['url'], item['thumbnailUrl']])


def get_photos(tabla: PrettyTable):
    """Carga todos los registros en la tabla recibida y la devuelve."""
    respuesta = requests.get(photos_url, timeout=10)
    tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        for item in respuesta.json():
            _cargar_fila(tabla, item)
    else:
        print(f'No se pudieron obtener los datos (HTTP {respuesta.status_code}).')
    return tabla


def get_photo_by_id(photo_id, tabla: PrettyTable):
    """Carga en la tabla el registro con el ID indicado."""
    respuesta = requests.get(f'{photos_url}/{photo_id}', timeout=10)
    tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        _cargar_fila(tabla, respuesta.json())
    else:
        print(f'No se pudo obtener el ID {photo_id} (HTTP {respuesta.status_code}).')
    return tabla


def post_photos(albumId, title, url, thumbnailUrl):
    """Crea un registro de prueba."""
    datos = {
        'albumId': albumId,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnailUrl,
    }
    respuesta = requests.post(photos_url, json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro creado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo crear (HTTP {respuesta.status_code}).')


def update_photo(photo_id, albumId, title, url, thumbnailUrl):
    """Actualiza un registro existente."""
    datos = {
        'albumId': albumId,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnailUrl,
    }
    respuesta = requests.put(f'{photos_url}/{photo_id}', json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro actualizado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar (HTTP {respuesta.status_code}).')


def delete_photo(photo_id):
    """Elimina el registro indicado."""
    respuesta = requests.delete(f'{photos_url}/{photo_id}', timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro {photo_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar (HTTP {respuesta.status_code}).')
