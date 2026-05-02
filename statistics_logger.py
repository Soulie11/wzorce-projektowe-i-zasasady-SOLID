from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Callable, List, ParamSpec, TypeVar
import functools
import statistics


class StatisticsLogger(ABC):
    @abstractmethod
    def display_statistics(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_execution_times(self) -> List[float]:
        raise NotImplementedError


@dataclass
class ExecutionTimesBaseStatistics(StatisticsLogger):
    _execution_times: List[float]

    def display_statistics(self) -> None:
        print(f"Czasy wykonania: {self._execution_times}")

    def get_execution_times(self) -> List[float]:
        return self._execution_times


class BaseStatisticsDecorator(StatisticsLogger):
    def __init__(self, wrapped: StatisticsLogger) -> None:
        self._wrapped = wrapped

    def get_execution_times(self) -> List[float]:
        return self._wrapped.get_execution_times()

    def display_statistics(self) -> None:
        self._wrapped.display_statistics()


class WithMeanStatisticsLogger(BaseStatisticsDecorator):
    def display_statistics(self) -> None:
        values = self.get_execution_times()
        if values:
            avg = statistics.mean(values)
            print(f"Srednia wynikow: {avg}")
        super().display_statistics()


class WithSummaryStatisticsLogger(BaseStatisticsDecorator):
    def display_statistics(self) -> None:
        values = self.get_execution_times()
        if values:
            total = sum(values)
            print(
                f"Ilosc: {len(values)}, Suma: {total}, Min: {min(values)}, Max: {max(values)}"
            )
        super().display_statistics()


P = ParamSpec("P")
R = TypeVar("R")


def with_mean_statistics_decorator(func: Callable[P, R]) -> Callable[P, R]:
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        self_obj = args[0]
        data = self_obj.get_execution_times()
        if data:
            avg = sum(data) / len(data)
            print(f"Srednia (dekorator fun): {avg}")
        return func(*args, **kwargs)

    return wrapper


def with_summary_statistics_decorator(func: Callable[P, R]) -> Callable[P, R]:
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        self_obj = args[0]
        data = self_obj.get_execution_times()
        if data:
            print(
                "Podsumowanie (dekorator fun) -> "
                f"Ilosc: {len(data)}, Suma: {sum(data)}, Min: {min(data)}, Max: {max(data)}"
            )
        return func(*args, **kwargs)

    return wrapper


class FunctionalDecoratedStatistics(ExecutionTimesBaseStatistics):
    @with_mean_statistics_decorator
    @with_summary_statistics_decorator
    def display_statistics(self) -> None:
        super().display_statistics()
