import json,os,sys,threading,unittest,urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from child_rights.core import CONFIG,analyze,demo,grafico
from child_rights.web import I18N,PAGINA
from child_rights.server import make_server
ROOT=os.path.join(os.path.dirname(__file__),"..")
class TestCore(unittest.TestCase):
    def test_demo_score(self):
        r=demo()["result"];self.assertEqual(r["score"],58);self.assertEqual(r["counts"]["total"],6)
    def test_all_done(self):
        r=analyze({"age":10,"items":[{"title":"x","category":"a","status":"done"}]})
        self.assertEqual((r["score"],r["level"]),(100,"strong"))
    def test_validation(self):
        with self.assertRaises(ValueError): analyze({"items":[]})
        with self.assertRaises(ValueError): analyze({"age":10,"items":[{"title":"x","status":"nope"}]})
        with self.assertRaises(ValueError): analyze({"items":[{"title":"x","status":"done"}]})
    def test_priorities_and_disclaimer(self):
        r=demo()["result"];self.assertEqual(r["priorities"][0]["status"],"urgent")
        self.assertIn("disclaimer",r["notes"]);self.assertIn("child",r["notes"])
    def test_grafico_deterministic(self):
        self.assertEqual(grafico(),grafico());self.assertIn(CONFIG["palette"],grafico())
    def test_i18n_parity_and_page(self):
        self.assertEqual(sorted(I18N["en"]),sorted(I18N["pt"]));self.assertEqual(sorted(I18N["en"]),sorted(I18N["es"]))
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage"): self.assertIn(s,PAGINA)
    def test_readmes_link(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            text=open(os.path.join(ROOT,f),encoding="utf-8").read()
            for link in ("README.md","README.pt-BR.md","README.es.md","demo.gif"): self.assertIn(link,text)
    def test_health_demo_endpoints(self):
        srv=make_server(0);port=srv.server_address[1]
        th=threading.Thread(target=srv.serve_forever,daemon=True);th.start()
        try:
            h=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health",timeout=5))
            self.assertTrue(h["ok"]);self.assertEqual(h["agente"],"ara1542")
            d=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo",timeout=5))
            self.assertEqual(d["result"]["score"],58)
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
