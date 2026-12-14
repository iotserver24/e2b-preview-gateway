import unittest
from examples.preview_url import preview_url

class URLs(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(preview_url('abc123', 3000, 'example.com'), 'https://preview-3000-abc123.example.com')
    def test_invalid(self):
        for args in [('a.b',3000,'example.com'), ('abc',65536,'example.com'), ('abc',0,'example.com'), ('abc',3000,'evil.com/path')]:
            with self.assertRaises(ValueError): preview_url(*args)
