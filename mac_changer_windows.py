import subprocess
import optparse
import re
import sys

def get_arguments():
   parser = optparse.OptionParser()
   parser.add_option("-i", "--interface", dest="interface", help="Name of the interface (e.g., Ethernet0)")
   parser.add_option("-m", "--mac", dest="new_mac", help="New MAC address (12 characters, e.g., 0A1122334455)")
   options, arguments = parser.parse_args()

   if not options.interface:
      parser.error("[-] Please specify an interface, use --help for more info.")
   if not options.new_mac:
      parser.error("[-] Please specify a new MAC address, use --help for more info.")
   
   # Clean the new MAC address by removing colons or dashes and converting to uppercase
   options.new_mac = options.new_mac.replace(":", "").replace("-", "").upper()
   return options

def mac_change(interface, new_mac):
   print(f"[+] Disabling adapter {interface}...")
   subprocess.call(f'powershell -Command "Disable-NetAdapter -Name \'{interface}\' -Confirm:$false"', shell=True)
   
   print(f"[+] Setting new MAC Address: {new_mac}...")
   subprocess.call(f'powershell -Command "Set-NetAdapterAdvancedProperty -Name \'{interface}\' -RegistryKeyword \'NetworkAddress\' -RegistryValue \'{new_mac}\'"', shell=True)
   
   print(f"[+] Enabling adapter {interface}...")
   subprocess.call(f'powershell -Command "Enable-NetAdapter -Name \'{interface}\' -Confirm:$false"', shell=True)

def get_current_mac(interface):
   try:
      # جلب معلومات كرت الشبكة عبر الباورشيل
      cmd = f'powershell -Command "Get-NetAdapter -Name \'{interface}\' | Select-Object -ExpandProperty MacAddress"'
      result = subprocess.check_output(cmd, shell=True).decode("UTF-8").strip()
      
      # تنظيف المخرجات والبحث عن الماك باستخدام الـ Regex
      mac_search = re.search(r"([0-9A-Fa-f]{2}[-:]?){5}[0-9A-Fa-f]{2}", result)
      if mac_search:
         return mac_search[0].replace("-", "").replace(":", "").upper()
   except subprocess.CalledProcessError:
      print(f"[-] Could not find interface: {interface}")
      sys.exit()

# التنفيذ الرئيسي
options = get_arguments()

print("[*] Verifying current MAC Address...")
old_mac = get_current_mac(options.interface)
print(f"[+] Current MAC: {old_mac}")

mac_change(options.interface, options.new_mac)

print("[*] Verifying target MAC Address...")
final_mac = get_current_mac(options.interface)

if final_mac == options.new_mac:
   print(f"\n[+] Success! MAC address changed to {final_mac}")
else:
   print(f"\n[-] Failed! MAC address is still {final_mac} (Run as Administrator)")