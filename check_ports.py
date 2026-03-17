import serial.tools.list_ports

print("===== AVAILABLE SERIAL PORTS =====\n")

ports = serial.tools.list_ports.comports()
for i, (port, desc, hwid) in enumerate(ports):
    print(f"{i+1}. Port: {port}")
    print(f"   Description: {desc}")
    print(f"   Hardware ID: {hwid}")
    print()

if not ports:
    print("No serial ports found!")
else:
    print("Which port is your Arduino connected to?")
