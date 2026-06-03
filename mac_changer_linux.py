#This code will take the interface and the new mac address from the user and change the mac address of 
#the specified interface to the new mac address provided by the user.
#run with sudo privileges and provide the interface and the new mac address as arguments.
import subprocess
import optparse
import re

#this line will take the interface and the new mac address from the user and store them in the options variable.
def get_arguments():
   parser = optparse.OptionParser()
   parser.add_option("-i", "--interface", dest="interface", help="Interface to change its MAC address")
   parser.add_option("-m", "--mac", dest="new_mac", help="New MAC address")
   options, arguments = parser.parse_args()

   if not options.interface:
      parser.error("[-] Please specify an interface, use --help for more info.")
   if not options.new_mac:
      parser.error("[-] Please specify a new MAC address, use --help for more info.")
   return options


#these lines will change the mac address of the specified interface.
def mac_change(interface, new_mac):
   subprocess.call(f"ifconfig {interface} down", shell=True)
   subprocess.call(f"ifconfig {interface} hw ether {new_mac}", shell=True)
   subprocess.call(f"ifconfig {interface} up", shell=True)
   print(f"[+] Mac address of {interface} changed to {new_mac}")


#filter mac address
def get_mac(interface):
   ifconfig_result = subprocess.check_output(f"ifconfig {interface}", shell=True).decode("UTF-8")
   mac_address = re.search(r"\w+\w:\w+\w:\w+\w:\w+\w:\w+\w:\w+\w", ifconfig_result)
   return mac_address[0]


options = get_arguments()
mac_change(options.interface, options.new_mac)
mac_address = get_mac(options.interface)


if mac_address == options.new_mac:
   print(f"[+] Mac address successfully changed to {options.new_mac}")
else:
   print(f"[-] Mac address not changed")