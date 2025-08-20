import unittest
from unittest.mock import patch
from examples.a05_decorator_usage.timer import complex_calculation

class TestTimerDecorator(unittest.TestCase):

    @patch('time.perf_counter', side_effect=[1.0, 2.5])
    @patch('builtins.print')
    def test_measure_time_output(self, mock_print, mock_perf_counter):
        complex_calculation(10)
        # デコレータが正しい実行時間を出力するか確認
        mock_print.assert_called_with("'complex_calculation' took 1.5000 seconds to execute.")
        
    def test_complex_calculation_result(self):
        # デコレータが元の関数の結果を正しく返すか確認
        # 0^2 + 1^2 + 2^2 = 0 + 1 + 4 = 5
        self.assertEqual(complex_calculation(3), 5)