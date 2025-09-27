import pika
import os

user = os.getenv('RABBITMQ_DEFAULT_USER', 'guest')
password = os.getenv('RABBITMQ_DEFAULT_PASS', 'guest')

credentials = pika.PlainCredentials(user, password)
parameters = pika.ConnectionParameters('rabbitmq', credentials=credentials)

connection = pika.BlockingConnection(parameters)
channel = connection.channel()

channel.queue_declare(queue='hello_teacher')

msg = 'Hello piter!'
channel.basic_publish(exchange='',
                      routing_key='hello_teacher',
                      body=msg)
print(f" [x] Sent '{msg}'")

connection.close()