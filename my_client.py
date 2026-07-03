from comm_utills import comm_utils
from threading import Thread
import socket


class my_client:
    def __init__(self, ip, port):
        self.soc = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.ip = ip
        self.port = port
        self.soc.connect((self.ip, self.port))

    def send_message(self, msg):
        comm_utils.send_message(self.soc, msg)

    def close(self):
        print('closing client socket')
        self.soc.close()

    def receive_one_message(self):
        return comm_utils.receive_message(self.soc)

    ''' - console version - print to screen (thread method)
    def receive(self):
        while True:
            response = self.receive_one_message()
            if response:
                print(response)

    '''
def test_console():
    client = my_client('127.0.0.1', 12345)
    t = Thread(target=client.receive, args=())
    t.start()

    name = input("what's your name?")

    while True:
        message = name + ": " + input()
        client.send_message(message)


if __name__ == "__main__":
    test_console()
