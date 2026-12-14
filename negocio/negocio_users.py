"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _cargar_fila(tabla, item):
    tabla.add_row([item['id'], item['name'], item['username'], item['email'], f"{item['address']['street']}, {item['address']['suite']}, {item['address']['city']}", item['phone'], item['website'], item['company']['name']])


def get_users(tabla: PrettyTable):
    """Carga todos los registros en la tabla recibida y la devuelve."""
    respuesta = requests.get(users_url, timeout=10)
    tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Correo', 'Dirección', 'Teléfono', 'Web', 'Empresa']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        for item in respuesta.json():
            _cargar_fila(tabla, item)
    else:
        print(f'No se pudieron obtener los datos (HTTP {respuesta.status_code}).')
    return tabla


def get_user_by_id(user_id, tabla: PrettyTable):
    """Carga en la tabla el registro con el ID indicado."""
    respuesta = requests.get(f'{users_url}/{user_id}', timeout=10)
    tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Correo', 'Dirección', 'Teléfono', 'Web', 'Empresa']
    tabla.max_width = 30

    if _respuesta_exitosa(respuesta) and respuesta.content:
        _cargar_fila(tabla, respuesta.json())
    else:
        print(f'No se pudo obtener el ID {user_id} (HTTP {respuesta.status_code}).')
    return tabla


def post_users(name, username, email, address, phone, website, company):
    """Crea un registro de prueba."""
    datos = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company,
    }
    respuesta = requests.post(users_url, json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro creado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo crear (HTTP {respuesta.status_code}).')


def update_user(user_id, name, username, email, address, phone, website, company):
    """Actualiza un registro existente."""
    datos = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company,
    }
    respuesta = requests.put(f'{users_url}/{user_id}', json=datos, timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro actualizado con éxito: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar (HTTP {respuesta.status_code}).')


def delete_user(user_id):
    """Elimina el registro indicado."""
    respuesta = requests.delete(f'{users_url}/{user_id}', timeout=10)

    if _respuesta_exitosa(respuesta):
        print(f'Registro {user_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar (HTTP {respuesta.status_code}).')
