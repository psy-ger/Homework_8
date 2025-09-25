import unittest
from unittest.mock import patch, Mock
from web_service import WebService
import requests


class TestWebService(unittest.TestCase):
    @patch('web_service.requests.get')
    def test_get_data_success(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"data": "test"}
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        result = WebService.get_data('http://fakeurl.com')
        self.assertEqual(result, {"data": "test"})
        mock_get.assert_called_once_with('http://fakeurl.com')

    @patch('web_service.requests.get')
    def test_get_data_404(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
            "404 Client Error")
        mock_get.return_value = mock_response

        with self.assertRaises(requests.exceptions.HTTPError):
            WebService.get_data('http://fakeurl.com')
        mock_get.assert_called_once_with('http://fakeurl.com')


if __name__ == '__main__':
    unittest.main()
python -c "import requests; print(requests.__version__)"
