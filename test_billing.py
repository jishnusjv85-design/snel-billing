import unittest
from unittest.mock import patch
import os
import httpx
from fastapi.testclient import TestClient
import app


class BillingTests(unittest.TestCase):
    def test_dashboard(self):
        client = TestClient(app.app,base_url="https://testserver")
        with patch.dict(os.environ,{},clear=True):
            self.assertIn("Sample tickets",client.get("/").text)
            self.assertEqual(client.get("/live").status_code,503)
            password = "test-only-password"
            os.environ.update(BILLING_PASSWORD=password,FRESHDESK_API_KEY="mock")
            self.assertEqual(client.get("/live").status_code,401)
            client.auth = ("billing",password)
            with patch.object(app,"tickets",return_value=(app.SAMPLE,False)),patch.object(app,"draft",return_value="test") as draft:
                self.assertIn("Invoice clarification",client.get("/live").text)
                self.assertEqual(client.post("/live").status_code,403)
                draft.assert_not_called()
                r=client.post("/live",headers={"origin":"https://testserver"},data={"approved":"yes","ticket":"101"})
                self.assertIn("Draft only",r.text)
                draft.assert_called_once()

    def test_filter(self):
        def respond(req):
            if req.url.path.endswith("/groups"):
                return httpx.Response(403)
            if req.url.path.endswith("/ticket_fields"):
                return httpx.Response(200,json=[{"name":"group_id","choices":{"Billing":7}}])
            return httpx.Response(200,json=[{"group_id":7},{"group_id":9}])
        fake=httpx.Client(base_url=app.BASE+"/",transport=httpx.MockTransport(respond))
        with patch.dict(os.environ,{},clear=True),patch.object(httpx,"Client",return_value=fake):
            self.assertEqual(app.tickets("mock"),([{"group_id":7}],False))
