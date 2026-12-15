import json, os, sys, tempfile, threading, unittest, urllib.request, urllib.parse
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ["ORDERS_PATH"] = os.path.join(tempfile.mkdtemp(), "orders.json")
from http.server import HTTPServer
from server import Handler

class TestVoice(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    def post(self, path, data):
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}{path}",
            data=urllib.parse.urlencode(data).encode(),
            headers={"Content-Type": "application/x-www-form-urlencoded"})
        return urllib.request.urlopen(req).read().decode()

    def test_welcome_menu(self):
        xml = self.post("/voice", {"CallSid": "CA1", "From": "+6281200000000"})
        self.assertIn("Dapur Sari", xml); self.assertIn("<Gather", xml)
        self.assertIn("Nasi Ayam Geprek", xml)

    def test_speech_order(self):
        xml = self.post("/voice/order", {"SpeechResult": "saya mau 2 nasi ayam geprek", "From": "+6281"})
        self.assertIn("Rp30.000", xml); self.assertIn("/voice/confirm", xml)

    def test_dtmf_order_and_confirm_saves(self):
        xml = self.post("/voice/order", {"Digits": "2", "From": "+6281"})
        self.assertIn("Rendang", xml)
        import re
        action = re.search(r'action="([^"]+)"', xml).group(1).replace("&amp;", "&")
        xml2 = self.post(action, {"Digits": "1"})
        self.assertIn("diterima", xml2)
        orders = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{self.port}/orders").read())
        self.assertTrue(any(o["item"].startswith("Nasi Rendang") for o in orders))

    def test_cancel_and_unknown(self):
        xml = self.post("/voice/order", {"SpeechResult": "pizza pepperoni"})
        self.assertIn("belum ada", xml)
        xml = self.post("/voice/order", {"Digits": "9"})
        self.assertIn("jam 8 pagi", xml)

if __name__ == "__main__":
    unittest.main()
