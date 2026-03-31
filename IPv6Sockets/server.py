import socket
import threading

connessioni_attive = 0
indirizzi_client = []
lock = threading.Lock() #evitare race condition

def init():
    HOST = "::" #Come localhost in ipv4 e ::1 ipv6 (supporta dual stack così)
        
    while True:
        print("Inserire la porta di connessione")
        try:
            PORT = int(input())
            break
        except:
            print("Porta non valida, isnerirla nuovamente")

    return HOST, PORT

    
def start_server():
    HOST, PORT = init()
    with socket.socket(socket.AF_INET6, socket.SOCK_STREAM) as ss:
        ss.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0) #Dual Stack
        ss.bind((HOST, PORT))
        ss.listen()
        print(f"in ascolto su {HOST}:{PORT}")
        
        #continua ad accettare connessioni
        while True:
            conn, addr = ss.accept()
            thread = threading.Thread(target=handle_client, args=(conn,addr))
            thread.start()
    
    
def handle_client(conn, addr):
    global connessioni_attive
    with lock:
        connessioni_attive += 1
        indirizzi_client.append((conn, addr))
        
        #se è il solo client connesso avvisa solo lui senza broadcast
        if connessioni_attive == 1:
            conn.sendall("Sei l'unico client connesso".encode())
        else:
            #broadcast avvisto connessione
            notify_all(f"Nuovo client connesso, ci sono {connessioni_attive} connessioni attive", conn, True)
        

    with conn: 
        
        while True:
            data = conn.recv(1024) #dimensione buffer
            
            #condizione chiusura connessione
            if not data or data.decode("utf8").strip().upper() == "EXIT":
                with lock:
                    #riduzione numero connessioni attive
                    connessioni_attive -= 1 
                    indirizzi_client.remove((conn, addr))
                    
                    #messaggio del server
                    if connessioni_attive == 0:
                        print("Nessun client connesso")
                    
                    #se c'è un solo client connesso avvisa solo lui senza broadcast
                    if connessioni_attive == 1:
                        indirizzi_client[0][0].sendall("Sei l'unico client connesso".encode())
                    else:
                        #broadcast avvisto disconnessione
                        notify_all(f"Un client si è disconnesso, ci sono {connessioni_attive} connessioni attive", connessioni_attive, True)
                break
            
            
            #broadcast messaggio ricevuto
            message = data.decode("utf8")
            
            notify_all(message, conn)
            
            
def notify_all(message, sender = None, server_message = False):
    global indirizzi_client

        
    for client, addr in indirizzi_client[:]:
        
        try:
        #messaggio personalizzato per il nuovo client connesso
            if client == sender:
                if server_message:
                    client.sendall(f"Server: {message}".encode())
                else:
                    client.sendall(f"Tu: {message}".encode())
                continue
        
            if server_message:
                client.sendall(f"Server: {message}".encode())
            else:
                client.sendall(f"{addr}: {message}".encode())
        except:
            pass
     
            
if __name__ == "__main__":
    start_server()
            
            
