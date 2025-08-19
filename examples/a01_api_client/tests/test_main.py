import unittest
import os
from unittest.mock import patch, MagicMock
import pandas as pd
from examples.a01_api_client.main import get_json_from_api, save_to_csv

class TestApiClient(unittest.TestCase):

    @patch('requests.get')
    def test_get_json_from_api_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [{"id": 1, "name": "Test User"}]
        mock_get.return_value = mock_response

        data = get_json_from_api("http://fakeapi.com/users")
        self.assertEqual(data, [{"id": 1, "name": "Test User"}])
        mock_get.assert_called_once_with("http://fakeapi.com/users")

    def test_save_to_csv(self):
        test_data = [{"name": "Taro", "age": 30}]
        test_filename = "test_output.csv"
        
        save_to_csv(test_data, test_filename)
        
        self.assertTrue(os.path.exists(test_filename))
        
        df = pd.read_csv(test_filename)
        self.assertEqual(df.shape[0], 1)
        self.assertEqual(df.iloc[0]['name'], "Taro")
        
        os.remove(test_filename)

if __name__ == '__main__':
    unittest.main()