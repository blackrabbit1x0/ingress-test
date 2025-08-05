import platform
import socket

print("✅ Ingress Test Successful")
print(f"OS: {platform.system()} {platform.release()}")
print(f"Hostname: {socket.gethostname()}")
print(f"IP: {socket.gethostbyname(socket.gethostname())}")
