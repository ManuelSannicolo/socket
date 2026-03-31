from scapy.all import *


try:
    print("Avvio dello sniffing dei pacchetti... (premi Ctrl+C per fermare)")
    
    def packet_callback(packet):
        if Ether in packet:
            print(f"\n--- Nuovo Frame Ricevuto (lungo {len(packet)} bytes) ---")
            print(f"  MAC Sorgente: {packet[Ether].src}")
            print(f"  MAC Dest:     {packet[Ether].dst}")
            print(f"  EtherType:    {hex(packet[Ether].type)}")
            
            # Controlla il tipo di pacchetto
            if packet[Ether].type == 0x0800:
                print("  Contenuto: Pacchetto IPv4")
            elif packet[Ether].type == 0x0806:
                print("  Contenuto: Pacchetto ARP")
            elif packet[Ether].type == 0x86DD:
                print("  Contenuto: Pacchetto IPv6")
            else:
                print(f"  Contenuto: Altro ({hex(packet[Ether].type)})")
    
    # Avvia lo sniffing
    sniff(prn=packet_callback, store=0)

    print("Socket Ethernet creato. Inizio sniffing (premi Ctrl+C per fermare)...")

    # 3. Loop per ricevere i frame
    while True:
        # Ricevi il frame grezzo (un blocco di byte)
        raw_frame, addr = s.recvfrom(65536) # Buffer grande
        
        print(f"\n--- Nuovo Frame Ricevuto (lungo {len(raw_frame)} bytes) ---")
        
        # Estraiamo l'header Ethernet (primi 14 byte)
        eth_header = raw_frame[:14]
        
        # Scompattiamo l'header
        # 6 byte: MAC Dest
        # 6 byte: MAC Sorgente
        # 2 byte: EtherType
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
    print("Errore: Impossibile accedere all'interfaccia di rete.")
    print("Questo script deve essere eseguito come amministratore.")
    print("Assicurati anche di aver installato Npcap (https://npcap.com)")
except Exception as e:
    print(f"Errore: {e}")
except KeyboardInterrupt:
    print("\nSniffing interrotto.")