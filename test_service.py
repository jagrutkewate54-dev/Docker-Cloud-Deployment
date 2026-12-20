from service import Handler, ThreadingHTTPServer
import unittest, threading, json, http.client

class ProbeTest(unittest.TestCase):
    def test_routes(self):
        with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
            t = threading.Thread(target=server.serve_forever)
            t.start()
            try:
                for path, code, key, value in [("/",200,"service","field-monitor"),
                                               ("/health",200,"status","ok"),
                                               ("/missing",404,"error","unknown route")]:
                    conn = http.client.HTTPConnection(*server.server_address, timeout=3)
                    conn.request("GET", path)
                    response = conn.getresponse()
                    self.assertEqual(response.status, code)
                    self.assertEqual(json.load(response)[key], value)
                    conn.close()
            finally:
                server.shutdown()
                t.join()
