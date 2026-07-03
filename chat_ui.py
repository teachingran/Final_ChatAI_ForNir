import tkinter as tk
from tkinter import scrolledtext, messagebox
from threading import Thread
from my_client import my_client


class ChatUI:
    def __init__(self, root, ip="127.0.0.1", port=12345):
        self.root = root
        self.root.title("Chat Client")

        self.client = None
        self.connected = False

        self.ip = ip
        self.port = port

        self.build_ui()

    def build_ui(self):
        top_frame = tk.Frame(self.root)
        top_frame.pack(padx=10, pady=10, fill=tk.X)

        tk.Label(top_frame, text="Name:").pack(side=tk.LEFT)
        self.name_entry = tk.Entry(top_frame, width=15)
        self.name_entry.pack(side=tk.LEFT, padx=5)

        tk.Label(top_frame, text="IP:").pack(side=tk.LEFT)
        self.ip_entry = tk.Entry(top_frame, width=15)
        self.ip_entry.insert(0, self.ip)
        self.ip_entry.pack(side=tk.LEFT, padx=5)

        tk.Label(top_frame, text="Port:").pack(side=tk.LEFT)
        self.port_entry = tk.Entry(top_frame, width=7)
        self.port_entry.insert(0, str(self.port))
        self.port_entry.pack(side=tk.LEFT, padx=5)

        self.connect_btn = tk.Button(top_frame, text="Connect", command=self.connect_to_server)
        self.connect_btn.pack(side=tk.LEFT, padx=5)

        self.chat_area = scrolledtext.ScrolledText(self.root, width=70, height=20, state=tk.DISABLED)
        self.chat_area.pack(padx=10, pady=5)

        bottom_frame = tk.Frame(self.root)
        bottom_frame.pack(padx=10, pady=10, fill=tk.X)

        self.message_entry = tk.Entry(bottom_frame)
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.message_entry.bind("<Return>", self.send_message)

        self.send_btn = tk.Button(bottom_frame, text="Send", command=self.send_message)
        self.send_btn.pack(side=tk.LEFT, padx=5)

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def connect_to_server(self):
        if self.connected:
            return

        name = self.name_entry.get().strip()
        ip = self.ip_entry.get().strip()

        try:
            port = int(self.port_entry.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Port must be a number")
            return

        if name == "":
            messagebox.showerror("Error", "Please enter your name")
            return

        try:
            self.client = my_client(ip, port)
            self.connected = True
            self.write_to_chat("Connected to server")

            self.connect_btn.config(state=tk.DISABLED)
            self.name_entry.config(state=tk.DISABLED)
            self.ip_entry.config(state=tk.DISABLED)
            self.port_entry.config(state=tk.DISABLED)

            t = Thread(target=self.receive_messages, daemon=True)
            t.start()

        except Exception as e:
            messagebox.showerror("Connection error", str(e))

    def send_message(self, event=None):
        if not self.connected:
            messagebox.showerror("Error", "You are not connected")
            return

        text = self.message_entry.get().strip()
        name = self.name_entry.get().strip()

        if text == "":
            return

        full_message = name + ": " + text

        try:
            self.client.send_message(full_message)
            self.write_to_chat("Me: " + text)
            self.message_entry.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Send error", str(e))

    def receive_messages(self):
        while self.connected:
            response = self.client.receive_one_message()

            if response is None:
                self.connected = False
                self.root.after(0, self.write_to_chat, "Disconnected from server")
                break

            self.root.after(0, self.write_to_chat, response)

    def write_to_chat(self, message):
        self.chat_area.config(state=tk.NORMAL)
        self.chat_area.insert(tk.END, message + "\n")
        self.chat_area.see(tk.END)
        self.chat_area.config(state=tk.DISABLED)

    def on_close(self):
        self.connected = False

        try:
            if self.client:
                self.client.close()
        except:
            pass

        self.root.destroy()


def main():
    root = tk.Tk()
    app = ChatUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
