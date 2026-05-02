import io
import unittest
from unittest.mock import patch

from statistics_logger import (
    ExecutionTimesBaseStatistics,
    WithMeanStatisticsLogger,
    WithSummaryStatisticsLogger,
    FunctionalDecoratedStatistics,
)


class TestStatisticsSystem(unittest.TestCase):
    def setUp(self) -> None:
        self.data = [2.0, 4.0, 6.0]

    def test_base_init(self) -> None:
        obj = ExecutionTimesBaseStatistics(self.data)
        self.assertEqual(obj.get_execution_times(), self.data)

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_base_display(self, fake_out: io.StringIO) -> None:
        ExecutionTimesBaseStatistics(self.data).display_statistics()
        text = fake_out.getvalue()
        self.assertIn("Czasy wykonania", text)
        self.assertIn("[2.0, 4.0, 6.0]", text)

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_object_mean(self, fake_out: io.StringIO) -> None:
        decorated = WithMeanStatisticsLogger(ExecutionTimesBaseStatistics(self.data))
        decorated.display_statistics()
        self.assertIn("Srednia wynikow: 4.0", fake_out.getvalue())

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_object_summary(self, fake_out: io.StringIO) -> None:
        decorated = WithSummaryStatisticsLogger(ExecutionTimesBaseStatistics(self.data))
        decorated.display_statistics()
        text = fake_out.getvalue()
        self.assertIn("Ilosc: 3", text)
        self.assertIn("Suma: 12.0", text)

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_functional_decorators(self, fake_out: io.StringIO) -> None:
        FunctionalDecoratedStatistics(self.data).display_statistics()
        text = fake_out.getvalue()
        self.assertIn("Srednia (dekorator fun): 4.0", text)
        self.assertIn("Podsumowanie (dekorator fun)", text)
        self.assertIn("Czasy wykonania", text)


if __name__ == "__main__":
    unittest.main()
