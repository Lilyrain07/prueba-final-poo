"""Solicitud y validación de datos para los menús de la API."""

from auxiliares.validaciones import validar_correo


def solicitar_entero(mensaje, minimo, maximo):
    while True:
        try:
            numero = int(input(mensaje))
            if minimo <= numero <= maximo:
                return numero
        except ValueError:
            pass
        print(f'>> Ingrese un número entero entre {minimo} y {maximo}.')


def solicitar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('>> Este campo es obligatorio.')


def solicitar_correo():
    while True:
        valido, resultado = validar_correo(input('Correo: '))
        if valido:
            return resultado
        print(f'>> {resultado}')


def solicitar_booleano(mensaje):
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in ('s', 'n'):
            return respuesta == 's'
        print('>> Responda s o n.')


def solicitar_direccion():
    return {
        'street': solicitar_texto('Calle: '),
        'suite': solicitar_texto('Departamento/Oficina: '),
        'city': solicitar_texto('Ciudad: '),
        'zipcode': solicitar_texto('Código postal: '),
        'geo': {
            'lat': solicitar_texto('Latitud: '),
            'lng': solicitar_texto('Longitud: '),
        },
    }


def solicitar_empresa():
    return {
        'name': solicitar_texto('Nombre de la empresa: '),
        'catchPhrase': solicitar_texto('Eslogan: '),
        'bs': solicitar_texto('Rubro: '),
    }
