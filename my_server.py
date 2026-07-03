from comm_utills import comm_utils
import select
import socket
import time 
from gemini_agent import gemini_agent

print_it = False
def my_print(msg):
    if print_it:
        print(msg)

class my_server:
    def __init__(self, port):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind(('',port))
        self.server_socket.listen()
        self.clients=[]
        self.__init_bool_gemini_agent__()
        self.__init_questions_gemini_agent__()
        

    def __init_bool_gemini_agent__(self):
        model = "gemini-2.5-flash"
        self.bool_agent = self.__generate_agent__(model, "system_msg_bool.txt")
        

    def __init_questions_gemini_agent__(self):
        model = "gemini-2.5-flash"
        self.question_agent = self.__generate_agent__(model, "‏‏system_msg_question.txt")

    def __generate_agent__(self, model, system_msg_file):
        system_msg = ""
        with open(system_msg_file, "r", encoding="utf-8") as f:
            system_msg = f.read()   
#        print(f"system_msg is:\n", system_msg)
        return gemini_agent(model, system_msg)
    

    def run_server(self):
        print("my good server is now listening...")

        self.messages_to_send = []

        while True:
            rlist, self.wlist, not_used = select.select(self.clients + [self.server_socket], 
                                                          self.clients, [])
            for soc in rlist:
                if soc == self.server_socket:
                    client_socket, addr = soc.accept()
                    self.clients.append(client_socket)
                else:
                    data = comm_utils.receive_message(soc)
                    if data:
                        self.messages_to_send.append((soc,data))
                    else:
                        self.clients.remove(soc)
                        soc.close()
            self.handle_request()

        self.server_socket.close()

    def handle_request(self):
        for message in self.messages_to_send:
            soc_sender,data = message
            for soc in self.clients:
                if soc in self.wlist and soc != soc_sender:
                    print(f'client data is: {data}')
                    comm_utils.send_message(soc, data)
            
            try:
                res = self.bool_agent.ask(data)
                print("bool_agent \n", res)
                if res == "true":
                    try:
                        suggestion = self.question_agent.ask(data)
                        print("question_agent \n", suggestion)
                        for soc in self.clients:
                            if soc in self.wlist: # and soc != soc_sender:
                                print(f'client data is: {data}')
                                comm_utils.send_message(soc, "AI Chat: " + suggestion)
                    except Exception as e:
                        print("failed to run question_agent:\n", e)
            except Exception as e:
                print("failed to run bool_agent:\n", e)

            self.messages_to_send.remove(message)

def main():
    server = my_server(12345)
    server.run_server()

if __name__ == "__main__":
    main()

