from abc import ABC, abstractmethod
import time
from datetime import datetime
from typing import Optional

class TimeProvider(ABC):
    """時間を提供するインターフェース"""
    @abstractmethod
    def now(self) -> float:
        """現在の時刻を取得する"""
        pass

class RealTimeProvider(TimeProvider):
    """実際の時間を提供するクラス"""
    def now(self) -> float:
        return time.time()

class MockTimeProvider(TimeProvider):
    """テスト用の固定時間を提供するクラス"""
    def __init__(self, time: float):
        self._time = time
    
    def now(self) -> float:
        return self._time
    
    def set_time(self, time: float) -> None:
        """時間を設定する（テスト用）"""
        self._time = time
