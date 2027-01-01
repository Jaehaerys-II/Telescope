import sqlite3
import tempfile
import unittest
from pathlib import Path

from Controller.Main_AI import app
from Model.repository import SQLiteFinanceRepository


class TestRepository(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / 'finance.sqlite3'
        self.repository = SQLiteFinanceRepository(self.path)
        self.data = {
            'user': {'id': 'demo-user', 'name': 'Example'},
            'income': [{'id': 'i1', 'user_id': 'demo-user', 'date': '2024-01-05',
                        'hours': 7.5, 'daily_hours': [7.5], 'hourly_rate_cents': 2000,
                        'tax_rate_basis_points': 1500, 'gross_cents': 15000,
                        'tax_cents': 2250, 'net_cents': 12750, 'description': 'Pay'}],
            'expenses': [{'id': 'e1', 'user_id': 'demo-user', 'date': '2024-01-01',
                          'category': 'rent', 'amount_cents': 100000, 'description': 'Rent'}],
        }

    def test_persistence_and_idempotent_seed(self):
        self.assertTrue(self.repository.seed_demo(self.data))
        other = SQLiteFinanceRepository(self.path)
        self.assertFalse(other.seed_demo(self.data))
        self.assertEqual(other.get_user('demo-user'), self.data['user'])
        self.assertEqual(other.list_income('demo-user'), self.data['income'])
        self.assertEqual(other.list_expenses('demo-user'), self.data['expenses'])
        self.assertEqual(other.list_income('another-user'), [])

    def test_failed_seed_rolls_back(self):
        self.data['expenses'][0]['user_id'] = 'missing-user'
        with self.assertRaises(sqlite3.IntegrityError):
            self.repository.seed_demo(self.data)
        self.assertIsNone(self.repository.get_user('demo-user'))
        self.assertEqual(self.repository.list_income('demo-user'), [])

    def test_api_uses_configured_repository(self):
        old_factory = app.config['FINANCE_REPOSITORY_FACTORY']
        self.addCleanup(app.config.__setitem__, 'FINANCE_REPOSITORY_FACTORY', old_factory)
        app.config['FINANCE_REPOSITORY_FACTORY'] = lambda: self.repository
        client = app.test_client()
        self.assertEqual(client.get('/api/demo').status_code, 404)
        self.repository.seed_demo(self.data)
        response = client.get('/api/demo')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), self.data)

    def test_seed_command_with_full_demo_dataset(self):
        old_factory = app.config['FINANCE_REPOSITORY_FACTORY']
        self.addCleanup(app.config.__setitem__, 'FINANCE_REPOSITORY_FACTORY', old_factory)
        app.config['FINANCE_REPOSITORY_FACTORY'] = lambda: SQLiteFinanceRepository(self.path)
        runner = app.test_cli_runner()
        result = runner.invoke(args=['seed-demo'])
        self.assertEqual(result.exit_code, 0, result.output)
        result = runner.invoke(args=['seed-demo'])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn('already exists', result.output)
        data = app.test_client().get('/api/demo').get_json()
        self.assertEqual(len(data['income']), 105)
        self.assertGreater(len(data['expenses']), 100)


if __name__ == '__main__':
    unittest.main()