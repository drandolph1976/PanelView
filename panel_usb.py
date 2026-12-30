import time
import serial


def transfer(port_name, payload, test=False):
    if test:
        payload = b'PVT:' + payload[4:]
    with serial.Serial(port_name, 115200, timeout=0, write_timeout=2) as port:
        port.dtr = False
        port.rts = True
        time.sleep(.12)
        port.reset_input_buffer()
        port.rts = False
        deadline = time.monotonic() + 16
        sent = False
        data = b''
        while time.monotonic() < deadline:
            time.sleep(.025)
            data = (data + port.read(4096))[-8192:]
            if not sent and b'PV_READY' in data:
                port.write(b'\r\n')
                time.sleep(.15)
                port.reset_input_buffer()
                sent = True
                data = b''
                for i in range(0, len(payload), 32):
                    port.write(payload[i:i+32])
                    time.sleep(.015)
                deadline = time.monotonic() + 6
            if sent:
                if (b'PV_TEST_OK' if test else b'PV_SAVED') in data:
                    print('USB test passed.' if test else 'Saved. Check the display for playback.')
                    return
                if b'PV_INVALID' in data:
                    if test: print(data[-80:])
                    raise ValueError('Panel rejected the settings. Check the Wi-Fi name and links.')
        raise ValueError('No save confirmation on USB.' if sent else 'Panel did not enter setup. Check the P4 USB connection.')


