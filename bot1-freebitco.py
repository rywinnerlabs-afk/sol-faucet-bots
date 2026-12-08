import requests, time, threading
from http.server import HTTPServer, BaseHTTPRequestHandler

# Your Solana wallet
SOL_ADDR = "G4sx6rwca4xVwpmCA9yotaTTgDg1qcfWxFroD52CCWkX"

# Keep alive server
class Alive(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot running")

def run_server():
    server = HTTPServer(('0.0.0.0', 8080), Alive)
    server.serve_forever()

# Start web server in background
threading.Thread(target=run_server, daemon=True).start()

# Claim function
def claim():
    try:
        s = requests.Session()
        s.headers.update({"User-Agent": "Mozilla/5.0"})
        r = s.get("https://freebitco.in")
        csrf = r.text.split('name="csrf_token" value="')[1].split('"')[0]
        r = s.post("https://freebitco.in/?op=free_play", data={
            "csrf_token": csrf,
            "submit_play": "Play+Now"
        })
        if "You have successfully claimed" in r.text:
            print("[FB] Claimed 200+ satoshis")
        else:
            print("[FB] On cooldown")
    except Exception as e:
        print(f"[FB] Error: {e}")

# Run every hour
while True:
    claim()
    time.sleep(3600)
