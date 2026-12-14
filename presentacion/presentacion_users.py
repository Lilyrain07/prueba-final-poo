"""Interacción con el usuario para el recurso users."""

from prettytable import PrettyTable

from negocio.negocio_users import (
    delete_user,
    get_users,
    get_user_by_id,
    post_users,
    update_user,
)
from presentacion.entradas_api import solicitar_correo, solicitar_direccion, solicitar_empresa, solicitar_entero, solicitar_texto


def _solicitar_id():
    return solicitar_entero('ID de usuario API [1-10]: ', 1, 10)


def _mostrar(tabla):
    if tabla.rows:
        print(tabla)


def obtener_users():
    _mostrar(get_users(PrettyTable()))


def obtener_user_por_id():
    _mostrar(get_user_by_id(_solicitar_id(), PrettyTable()))


def crear_user():
    name = solicitar_texto('Nombre: ')
    username = solicitar_texto('Nombre de usuario: ')
    email = solicitar_correo()
    address = solicitar_direccion()
    phone = solicitar_texto('Teléfono: ')
    website = solicitar_texto('Sitio web: ')
    company = solicitar_empresa()
    post_users(name, username, email, address, phone, website, company)


def actualizar_user():
    user_id = _solicitar_id()
    name = solicitar_texto('Nombre: ')
    username = solicitar_texto('Nombre de usuario: ')
    email = solicitar_correo()
    address = solicitar_direccion()
    phone = solicitar_texto('Teléfono: ')
    website = solicitar_texto('Sitio web: ')
    company = solicitar_empresa()
    update_user(user_id, name, username, email, address, phone, website, company)


def eliminar_user():
    delete_user(_solicitar_id())
