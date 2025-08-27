from dataclasses import dataclass, field
from typing import Any, Callable, List
from datetime import datetime

@dataclass
class EventArgs:
    """イベント引数の基底クラス"""
    timestamp: datetime = field(default_factory=datetime.now)

@dataclass
class RecipeEventArgs(EventArgs):
    """レシピ関連のイベント引数"""
    success: bool
    recipe_name: str

class Event:
    """イベントを管理するクラス"""
    def __init__(self):
        self._handlers: List[Callable[[Any], None]] = []
    
    def add_handler(self, handler: Callable[[Any], None]) -> None:
        """イベントハンドラーを追加する"""
        if handler not in self._handlers:
            self._handlers.append(handler)
    
    def remove_handler(self, handler: Callable[[Any], None]) -> None:
        """イベントハンドラーを削除する"""
        if handler in self._handlers:
            self._handlers.remove(handler)
    
    def invoke(self, args: EventArgs) -> None:
        """イベントを発火する"""
        for handler in self._handlers:
            handler(args)

@dataclass
class EventManager:
    """イベントの管理を担当するクラス"""
    on_recipe_success: Event = field(default_factory=Event)
    on_recipe_failed: Event = field(default_factory=Event)
    on_recipe_completed: Event = field(default_factory=Event)
    
    def trigger_success(self, recipe_name: str) -> None:
        """レシピ成功イベントを発火する"""
        args = RecipeEventArgs(success=True, recipe_name=recipe_name)
        self.on_recipe_success.invoke(args)
        self.on_recipe_completed.invoke(args)
    
    def trigger_failure(self, recipe_name: str) -> None:
        """レシピ失敗イベントを発火する"""
        args = RecipeEventArgs(success=False, recipe_name=recipe_name)
        self.on_recipe_failed.invoke(args)
