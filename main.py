import requests
import random
import string
import os
import time

API_BASE = "https://api.mail.tm"

def random_string(length=10):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

def get_domain():
    r = requests.get(f"{API_BASE}/domains")
    r.raise_for_status()
    domains = r.json().get("hydra:member", [])
    if not domains:
        raise Exception("No hay dominios disponibles en mail.tm")
    return domains[0]["domain"]

def create_account(address, password):
    payload = {"address": address, "password": password}
    r = requests.post(f"{API_BASE}/accounts", json=payload)
    if r.status_code == 201:
        return r.json()
    else:
        raise Exception(f"Error creando cuenta: {r.status_code} - {r.text}")

def save_account(folder, index, address, password):
    os.makedirs(folder, exist_ok=True)
    filepath = os.path.join(folder, f"cuenta_{index}.txt")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"Email:    {address}\n")
        f.write(f"Password: {password}\n")
    print(f"[+] Guardada: {filepath}")

def main():
    output_folder = "output"
    try:
        cantidad = int(input("¿Cuántas cuentas quieres crear? "))
    except ValueError:
        print("Número inválido.")
        return

    domain = get_domain()
    print(f"[*] Dominio detectado: {domain}\n")

    for i in range(1, cantidad + 1):
        username = random_string(12)
        password = random_string(16)
        address = f"{username}@{domain}"

        try:
            create_account(address, password)
            save_account(output_folder, i, address, password)
        except Exception as e:
            print(f"[-] Error en cuenta {i}: {e}")

        time.sleep(1.5)

    print(f"\n[✓] Proceso terminado. Revisa la carpeta '{output_folder}/'.")

if __name__ == "__main__":
    main()