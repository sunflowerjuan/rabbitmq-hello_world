# RABBITMQ - HELLO WORD

Para empezar se levanta el contenedor con el servicio de rabbitmq-alpine al que se le asignan las credencialees de acceso que se encuentran en el archivo de entorno

## HOLA MUNDO

Utilizaremos el lenguaje de programacion python con el que crearemos dos programas repartidos en distintos contenedores; Un emisor de mensajes y un receptor que recibe mensjes y los imprime.

![diagrama](img/diagram.png)

### SENDING

Crearemos todo lo necesario para el funcionamiento de nuestro provider, usaremos la imagen de python `python:3.11-slim` y crearemos un archivo de nombre `send.py` en el cual crearemos la logica necesaria para que funcione como nuestro proveedor de mensajes.

Leeremos las credenciales de las variables de entorno y las utilizaremos para establecer nuestra conexion al servidor de rabbitmq

Levantamos nuestros servicios y vemos la salida del provider:

![provider](img/provider.png)

### RECIVING

Luego crearemos el codigo necesario utilizando la misma version de python para nuestro `receive.py` que estara escuchando todos los mensajes que llegan del provider, nos conectaremos utilizando la misma logica del `send.py`. Agregamos nuestro servicio al docker-compose lo subimos y vamos a la salida por consola de nuestro consumer:

![provider](img/hello-world.png)
