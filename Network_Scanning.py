import scapy.all as scapy
import optparse

#to get the user input
def get_argument():
   parser = optparse.OptionParser() #to create an object of OptionParser class
   parser.add_option("-r",'--range', dest="network_ip", help="To enter device Ip of Network range")
   #-r is the short form of --range
   # and dest is the name of variable that will store the value of user input 
   # and help is to give a description about the option
   #options, arguments =parser.parse_args()
   options =parser.parse_args()[0]
   #check if user specify an ip address
   if not options.network_ip:
      parser.error("[-] please specify an Ip Address, -h for help")
   
   return options

#to scan the network and get the list of all devices connected to the network
def scan(network_ip):
   #ARP request: is a protocol used to map an IP address to a MAC address in a local network.
   #The ARP request is sent as a broadcast message to all devices in the network, and the device with the matching IP address will respond with its MAC address.
   arp_request=scapy.ARP(pdst=network_ip) #pdst is the parameter to specify the target IP address or network range
   arp_broadcast= scapy.Ether(dst="ff:ff:ff:ff:ff:ff") #to create a broadcast packet to send the arp request to all devices in the network
   arp_request_broadcast= arp_broadcast/arp_request #to combine the arp request and broadcast packet to create a complete packet to send to the network
   #The srp() function is used to send and receive packets at the data link layer (Layer 2) of the OSI model.
   #It sends a packet and waits for a response, returning a list of answered and unanswered packets.
   answered = scapy.srp(arp_request_broadcast, timeout=1, verbose=False) [0] # [0]to see only successful request without (Unanswered) request    
   client_list = []
   for ans in answered:
      client_dict = {"ip":ans[1].psrc , "mac": ans[1].hwsrc} #to create a dictionary to store the IP address and MAC address of each device responded in the network
      client_list.append(client_dict)
   return client_list

#display the result
def display_clients(clients):
   print("Ip Address \t |Mac Address")
   #print(f"{"-"*17}|{"-"*17}")
   print("-" * 17 + "|" + "-" * 17)
   for client in clients:
      print(f"{client['ip']} \t |{client['mac']}")

options= get_argument()
client_list=scan(options.network_ip)
display_clients(client_list)