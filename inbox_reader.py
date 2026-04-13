import requests

API_BASE = "https://api.mail.tm"

def get_token(address, password):
    payload = {"address": address, "password": password}
    r = requests.post(f"{API_BASE}/token", json=payload)
    r.raise_for_status()
    return r.json()["token"]

def get_messages(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/messages", headers=headers)
    r.raise_for_status()
    return r.json().get("hydra:member", [])

def main():
    address = input("Email: ").strip()
    password = input("Password: ").strip()

    try:
        token = get_token(address, password)
    except Exception as e:
        print(f"[-] Login fallido: {e}")
        return

    messages = get_messages(token)
    if not messages:
        print("[*] Bandeja vacía.")
        return

    for msg in messages:
        print(f"\nDe: {msg['from']['address']}")
        print(f"Asunto: {msg['subject']}")
        print(f"Fecha: {msg['createdAt']}")
        print("-" * 40)

if __name__ == "__main__":
    main()