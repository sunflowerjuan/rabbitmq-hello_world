# RABBITMQ - HELLO WORD

Para empezar se levanta el contenedor con el servicio de rabbitmq-alpine al que se le asignan las credencialees de acceso en el .env

## HOLA MUNDO

Utilizaremos el lenguaje de programacion python con el que generaremos dos programas; Un emisor de mensajes y un receptor que recibe mensjes y los imprime.

![diagrama](img/diagram.png)

### PROVIDER

Crearemos todo lo necesario para el funcionamiento de nuestro provider, usaremos la imagen de python `python:3.11-slim` y crearemos un archivo de nombre `send.py` en el cual crearemos la logia necesaria para nuestro proveedor de mensajes.

Leeremos las credenciales de las variables de entorno y las utilizaremos para establecer nuestra conexion al servidor de rabbitmq
