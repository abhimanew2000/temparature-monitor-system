import json
from django.test import TestCase


class TemperatureApiTests(TestCase):
    def test_post_and_get_temperature_reading(self):
        post_res = self.client.post(
            '/api/temperature/',
            data=json.dumps({'celsius': 42.5}),
            content_type='application/json',
        )
        self.assertEqual(post_res.status_code, 201)
        payload = post_res.json()
        self.assertEqual(payload['celsius'], 42.5)
        self.assertEqual(payload['fahrenheit'], 108.5)

        get_res = self.client.get('/api/temperature/')
        self.assertEqual(get_res.status_code, 200)
        body = get_res.json()
        self.assertEqual(body['total'], 1)
        self.assertEqual(body['items'][0]['celsius'], 42.5)
