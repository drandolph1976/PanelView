import sys, json, time, serial
from setup import parse, probe, encode

def save():
    cfg = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
    feeds = []
    for row in cfg["rows"]:
        if not row["link"]:
            continue
        ip, path = parse(row["link"])
        if feeds and host != ip:
            raise ValueError("Use a single recorder.")
        host = ip
        name = row["name"].strip()
        if not name or not name.isascii() or len(name)>22:
            raise ValueError("Enter an ASCII camera name up to 22 characters.")
        probe(host,path)
        feeds.append((name,path))
    if not feeds:
        raise ValueError("Enter at least one camera link.")
    payload = encode(cfg["ssid"],cfg["password"],host,feeds)
    from panel_usb import transfer
    transfer('COM8', payload)
try:
    save()
except (OSError,ValueError,TypeError) as e:
    print(str(e) if type(e) is ValueError and not str(e).startswith("Port") else "Check the recorder URL, network and USB connection.")
    sys.exit(1)

