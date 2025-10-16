from django.test import TestCase

class EmissionsAPITest(TestCase):
    def test_get_emissions_ok(self):
        resp = self.client.get('/api/emissions/')
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(isinstance(resp.json(), list))