import unittest
from app import app

class TaskFlowTestCase(unittest.TestCase):

    def setUp(self):
        # Configura o Flask para o ambiente de teste
        app.config['TESTING'] = True
        self.client = app.test_client()

    def test_pagina_principal_carrega(self):
        # Testa se o index.html é carregado corretamente
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()