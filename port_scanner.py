**port_scanner.py**
```python
import socket

def port_scanner(target, ports):
    print(f"\n🔍 Scanning {target} ...")
    for port in ports:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            result = s.connect_ex((target, port))
            if result == 0:
                print(f"✅ Port {port} is OPEN")
            s.close()
        except Exception:
            pass

if __name__ == "__main__":
    target = "127.0.0.1"   # change to an IP you are allowed to test
    ports = [21, 22, 80, 443, 8080]
    port_scanner(target, ports)
