import socket
import threading


connected = True
lock = threading.Lock()
def init():
    while True:
        print("Inserire l'indirizzo del server")
    
        HOST = input()
        break
        

    while True:
        print("Inserire la porta di connessione")
        try:
            PORT = int(input())
            break
        except:
            print("Porta non valida, isnerirla nuovamente")
            
    return HOST, PORT
        



def start_client():
    global connected
    HOST, PORT = init()
    
    with socket.socket(socket.AF_INET6, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        

        connected = True
        
        #thread stampa messaggi e invio messaggi
        threading.Thread(target=print_messages, args=(s,), daemon=True).start()
        send_messages(s)
            


def send_messages(s):
    global connected
    while True:
        message = input()
        
        s.sendall(message.encode())
        
        #condizione chiusura client
        if message.strip().upper() == "EXIT":
            print("Chiusura connessione in corso...")
            connected = False
            s.close()
            break

def print_messages(s, ):
    global connected
    while True:
        if not connected:
            break
        
        data = s.recv(1024)
        if not data:
            connected = False
            s.close()
            break
        
        print(data.decode("utf8"))
        
        
if __name__ == "__main__":
    start_client()

