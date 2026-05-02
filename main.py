from statistics_logger import (
    ExecutionTimesBaseStatistics,
    WithMeanStatisticsLogger,
    WithSummaryStatisticsLogger,
    FunctionalDecoratedStatistics,
)


def client_code() -> None:
    samples = [1.5, 2.0, 3.5, 4.0, 5.0]

    print("--- Test dekoratorow obiektowych ---")
    base = ExecutionTimesBaseStatistics(samples)
    wrapped = WithMeanStatisticsLogger(WithSummaryStatisticsLogger(base))
    wrapped.display_statistics()

    print("\n--- Test dekoratorow funkcyjnych ---")
    FunctionalDecoratedStatistics(samples).display_statistics()


if __name__ == "__main__":
    client_code()
