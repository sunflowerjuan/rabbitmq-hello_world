import pika
import os

# Read RabbitMQ credentials from environment variables
def main():
    user = os.getenv('RABBITMQ_DEFAULT_USER', 'guest')
    password = os.getenv('RABBITMQ_DEFAULT_PASS', 'guest')

    # Set up connection parameters with credentials
    credentials = pika.PlainCredentials(user, password)
    parameters = pika.ConnectionParameters('rabbitmq', credentials=credentials)

    # Establish connection and channel
    connection = pika.BlockingConnection(parameters)
    channel = connection.channel()

    channel.queue_declare(queue='hello_teacher')

    def callback(ch, method, properties, body):
        print(f" [x] Received {body}")

    channel.basic_consume(queue='hello_teacher',
                          auto_ack=True,
                          on_message_callback=callback)
    print(' [*] Waiting for messages. To exit press CTRL+C')
    channel.start_consuming()
    
if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('Interrupted')
        try:
            sys.exit(0)
        except SystemExit:
            os._exit(0)