class comm_utils:
    def send_message(soc, msg):
        msg_size  = str(len(msg))
        filled_size = msg_size.zfill(4)
        msg = filled_size + msg
#        print(f'msg to be sent ==> {msg}')
        soc.send(msg.encode())

    def receive_message(soc):
        try:
            len = soc.recv(4).decode()
            len = int(len.lstrip('0'))
 #           print(f"msg received's len is {len}")
            msg = soc.recv(len).decode()
 #           print(f"msg received is ==> {msg}")
            return msg
        except:
            return None


def test_me():
    msg = comm_utils.encode_msg("hello world!")
    print(msg)

if __name__ == "__main__":
    test_me()