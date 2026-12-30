"""PanelView USB provisioning. Run in the Espressif Python environment."""
import base64
import getpass
import ipaddress
import re
import socket
import struct
import time
from urllib.parse import urlsplit


def parse(link):
    url = urlsplit(link.strip())
    if (url.scheme, url.port) not in [('rtsp', 7447), ('rtsps', 7441)]:
        raise ValueError('Expected a Protect link on 7441 or 7447.')
    if url.username or not re.fullmatch('/[A-Za-z0-9_./~%+-]{1,191}', url.path):
        raise ValueError('Expected a Protect token path without a username.')
    return str(ipaddress.IPv4Address(url.hostname)), url.path


def probe(host, path):
    with socket.create_connection((host, 7447), timeout=5) as sock:
        sock.sendall((f'DESCRIBE rtsp://{host}:7447{path} RTSP/1.0\r\n'
                      'CSeq: 1\r\nAccept: application/sdp\r\n\r\n').encode())
        with sock.makefile('rb') as stream:
            if not stream.readline(1024).startswith(b'RTSP/1.0 200'):
                raise ValueError('Recorder rejected DESCRIBE.')
            size = 0
            for _ in range(64):
                line = stream.readline(2048).lower()
                if line == b'\r\n':
                    break
                if line.startswith(b'content-length:'):
                    size = int(line.split(b':')[1])
            if not 0 < size <= 16384:
                raise ValueError('Missing SDP description.')
            data = stream.read(size).lower()
            if b'm=video' not in data or b'h264/' not in data:
                raise ValueError('No H.264 advertised. Check codec and stream quality.')
            profile = re.search(rb'profile-level-id=([0-9a-f]{6})', data)
            if profile and profile[1][:2] not in (b'42', b'4d'):
                print('Warning - advertised profile is outside Baseline and Main. Playback may fail.')
            print('Recorder advertises H.264. Playback still needs testing on the panel.')


def encode(ssid, password, host, feeds):
    if not 1 <= len(ssid.encode()) <= 32 or len(password.encode()) > 64:
        raise ValueError('Check SSID and password lengths.')
    if not 1 <= len(feeds) <= 12:
        raise ValueError('Enter 1 to 12 cameras.')
    blob = struct.pack('33s65s16sB', ssid.encode(), password.encode(), host.encode(), len(feeds))
    for name, path in feeds:
        blob += struct.pack('23s193s', name.encode('ascii'), path.encode('ascii'))
    return b'PV1:' + base64.b64encode(blob.ljust(2707, b'\0')) + b'\n'


def main():
    print('Uses unencrypted RTSP on TCP 7447. Use only on a trusted LAN.')
    feeds = []
    while len(feeds) < 12:
        name = input('Camera name (blank to finish): ').strip()
        if not name:
            break
        if not name.isascii() or not name.isprintable() or len(name) > 22:
            raise ValueError('Use up to 22 printable ASCII characters.')
        ip, path = parse(getpass.getpass('Protect Low stream URL (hidden): '))
        if feeds and host != ip:
            raise ValueError('Use one recorder IP for all cameras.')
        host = ip
        try:
            probe(host, path)
        except (OSError, ValueError) as error:
            print('Probe failed.', error)
            if input('Save anyway? [y/N] ').lower() != 'y':
                return
        feeds.append((name, path))
    if not feeds:
        return
    port = input('P4 UART COM port (blank for test only): ').strip()
    if not port:
        return
    import serial
    payload = encode(input('Wi-Fi SSID: '), getpass.getpass('Wi-Fi password: '), host, feeds)
    from panel_usb import transfer
    transfer(port, payload)

if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyboardInterrupt) as error:
        raise SystemExit(str(error))

