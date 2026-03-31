import socket

try:
    # 1. Creare il socket
    # Frame Layer 2, RAW, 3: tutti i protocolli
    # ntohs(0x0003) o ETH_P_ALL = Ascolta TUTTI i protocolli Ethernet
    # (0x0800 sarebbe solo IPv4, 0x0806 solo ARP, ecc.)
    s = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.htons(0x0003))
    
    s.bind(("eth0", 0)) 

    print("Socket Ethernet creato. Inizio sniffing (premi Ctrl+C per fermare)...")

    while True:
        # si ricevi il frame grezzo (un blocco di byte)
        raw_frame, addr = s.recvfrom(65536) 
        
        print(f"\n--- Nuovo Frame Ricevuto (lungo {len(raw_frame)} bytes) ---")
        
        # Estraiamo l'header Ethernet (primi 14 byte)
        eth_header = raw_frame[:14]
        
        # Si lavora sull'header
        dest_mac = eth_header[0:6].hex(':')
        src_mac = eth_header[6:12].hex(':')
        eth_type = socket.ntohs(int.from_bytes(eth_header[12:14], 'big'))

        print(f"  MAC Sorgente: {src_mac}")
        print(f"  MAC Dest:     {dest_mac}")
        print(f"  EtherType:    {hex(eth_type)}")

        # Possiamo ispezionare l'EtherType per vedere cosa c'è dentro
        if eth_type == 0x0800: # 0x0800 = IPv4
            print("  Contenuto: Pacchetto IPv4")
        elif eth_type == 0x0806: # 0x0806 = ARP
            print("  Contenuto: Pacchetto ARP")
        elif eth_type == 0x86DD: # 0x86DD = IPv6
            print("  Contenuto: Pacchetto IPv6")
        else:
            print(f"  Contenuto: Altro ({hex(eth_type)})")

except PermissionError:
    print("Errore: Impossibile creare il socket.")
    print("Questo script deve essere eseguito con privilegi di amministratore (es. 'sudo python ...').")
except OSError as e:
    print(f"Errore: {e}")
    print("Assicurati che l'interfaccia (es. 'eth0') sia corretta.")
except KeyboardInterrupt:
    print("\nSniffing interrotto.")