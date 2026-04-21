import socket

TARGET = 'scanme.nmap.org'
ports = {
    "FTP": 21, "SSH": 22, "SMTP": 25, "DNS": 53,
    "HTTP": 80, "POP3": 110, "HTTPS": 443, "HTTP-Alt": 8080,
}

for service, port in ports.items():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1)
        result = s.connect_ex((TARGET, port))
        status = "ОТКРЫТ" if result == 0 else "закрыт"
        print(f'{port}/tcp {status} ({service})')