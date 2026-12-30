"""Windows / ESP-IDF installation helper for the precompiled firmware."""
from pathlib import Path
import subprocess
import sys
import re
from serial.tools.list_ports import comports

root = Path(__file__).resolve().parent
for port in comports():
    print(port.device, port.description)
print('Connect the P4 UART port. Flashing replaces the existing P4 application.')
port = input('COM port to flash (blank skips flashing): ').strip().upper()
if port:
    if not re.fullmatch('COM[0-9]+', port):
        raise SystemExit('Expected COM followed by digits.')
    command = [sys.executable, '-m', 'esptool', '--chip', 'esp32p4', '--port', port]
    if input('Type FLASH to replace the P4 firmware: ') != 'FLASH':
        raise SystemExit('Cancelled')
    subprocess.run(command + ['write_flash', '@flash_args'], cwd=root / 'firmware', check=True)
print("Use Settings on the panel to configure cameras and sensors.")
