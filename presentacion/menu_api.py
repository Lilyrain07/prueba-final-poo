"""Menús de la API JSONPlaceholder."""

import requests

from presentacion.presentacion_posts import (
    actualizar_post,
    crear_post,
    eliminar_post,
    obtener_posts,
    obtener_post_por_id,
)
from presentacion.presentacion_comments import (
    actualizar_comment,
    crear_comment,
    eliminar_comment,
    obtener_comments,
    obtener_comment_por_id,
)
from presentacion.presentacion_albums import (
    actualizar_album,
    crear_album,
    eliminar_album,
    obtener_albums,
    obtener_album_por_id,
)
from presentacion.presentacion_photos import (
    actualizar_photo,
    crear_photo,
    eliminar_photo,
    obtener_photos,
    obtener_photo_por_id,
)
from presentacion.presentacion_todos import (
    actualizar_todo,
    crear_todo,
    eliminar_todo,
    obtener_todos,
    obtener_todo_por_id,
)
from presentacion.presentacion_users import (
    actualizar_user,
    crear_user,
    eliminar_user,
    obtener_users,
    obtener_user_por_id,
)


def _menu_operaciones(grupo, funciones):
    nombres = ["GET (todos)", "GET por ID", "POST", "PUT", "DELETE"]
    acciones = {str(i): funcion for i, funcion in enumerate(funciones, 1)}

    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        for numero, nombre in enumerate(nombres, 1):
            print(f"{numero}. {nombre}")
        print("0. Volver")

        opcion = input("\nSeleccione una opción: ").strip()
        if opcion == "0":
            return
        if opcion not in acciones:
            print("\n>> Opción no válida.")
            continue
        try:
            acciones[opcion]()
        except requests.RequestException as error:
            print(f"\n>> Error al conectar con la API: {error}")


def menu_posts():
    _menu_operaciones('posts', [
        obtener_posts, obtener_post_por_id, crear_post, actualizar_post, eliminar_post,
    ])


def menu_comments():
    _menu_operaciones('comments', [
        obtener_comments, obtener_comment_por_id, crear_comment, actualizar_comment, eliminar_comment,
    ])


def menu_albums():
    _menu_operaciones('albums', [
        obtener_albums, obtener_album_por_id, crear_album, actualizar_album, eliminar_album,
    ])


def menu_photos():
    _menu_operaciones('photos', [
        obtener_photos, obtener_photo_por_id, crear_photo, actualizar_photo, eliminar_photo,
    ])


def menu_todos():
    _menu_operaciones('todos', [
        obtener_todos, obtener_todo_por_id, crear_todo, actualizar_todo, eliminar_todo,
    ])


def menu_users():
    _menu_operaciones('users', [
        obtener_users, obtener_user_por_id, crear_user, actualizar_user, eliminar_user,
    ])


def menu_api():
    grupos = {
    "1": ("posts", menu_posts),
    "2": ("comments", menu_comments),
    "3": ("albums", menu_albums),
    "4": ("photos", menu_photos),
    "5": ("todos", menu_todos),
    "6": ("users", menu_users),
    }

    while True:
        print("\n=== API JSONPlaceholder ===")
        for numero, (nombre, _) in grupos.items():
            print(f"{numero}. {nombre}")
        print("0. Volver al menú principal")

        opcion = input("\nSeleccione el grupo de datos: ").strip()
        if opcion == "0":
            return
        if opcion in grupos:
            grupos[opcion][1]()
        else:
            print("\n>> Opción no válida.")
