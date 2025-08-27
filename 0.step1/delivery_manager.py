from dataclasses import dataclass
from typing import List, Optional, Tuple, Set
from time_provider import TimeProvider, RealTimeProvider
from event_manager import EventManager
from recipe_manager import RecipeManager

@dataclass
class KitchenObjectSO:
    """キッチンオブジェクトのデータクラス"""
    name: str

@dataclass
class RecipeSO:
    """レシピのデータクラス"""
    name: str
    kitchen_object_so_list: List[KitchenObjectSO]

class PlateKitchenObject:
    """皿に乗ったキッチンオブジェクトを管理するクラス"""
    def __init__(self):
        self._kitchen_object_so_list: List[KitchenObjectSO] = []
    
    def add_kitchen_object_so(self, kitchen_object_so: KitchenObjectSO) -> None:
        """キッチンオブジェクトを追加する"""
        self._kitchen_object_so_list.append(kitchen_object_so)
    
    def get_kitchen_object_so_list(self) -> List[KitchenObjectSO]:
        """キッチンオブジェクトのリストを取得する"""
        return self._kitchen_object_so_list

class DatabaseManager:
    """データベースアクセスを管理するクラス"""
    def get_recipe_by_name(self, recipe_name: str) -> Tuple[str, tuple]:
        """レシピ名からレシピを取得する（SQLインジェクション対策済み）
        
        Args:
            recipe_name (str): 検索するレシピ名
            
        Returns:
            Tuple[str, tuple]: パラメータ化されたクエリと値のタプル
        """
        query = "SELECT * FROM recipes WHERE name = %s"
        params = (recipe_name,)
        print(f"実行クエリ: {query} パラメータ: {params}")
        return query, params

class DeliveryManager:
    """配達を管理するクラス"""
    _instance = None

    def __new__(cls, time_provider: Optional[TimeProvider] = None):
        if cls._instance is None:
            cls._instance = super(DeliveryManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self, time_provider: Optional[TimeProvider] = None):
        if self._initialized:
            return
            
        self._time_provider = time_provider or RealTimeProvider()
        self._recipe_manager = RecipeManager()
        self._event_manager = EventManager()
        self._db_manager = DatabaseManager()
        self._last_recipe_spawn_time = self._time_provider.now()
        self._recipe_spawn_time_max = 4
        self._initialized = True

    def deliver_recipe(self, plate_kitchen_object: PlateKitchenObject) -> None:
        """レシピの配達を試みる
        
        Args:
            plate_kitchen_object (PlateKitchenObject): 配達する皿
            
        Raises:
            ValueError: plate_kitchen_objectがNoneの場合
        """
        if plate_kitchen_object is None:
            raise ValueError("plate_kitchen_object cannot be None")
        
        plate_ingredients = set(plate_kitchen_object.get_kitchen_object_so_list())
        waiting_recipes = self._recipe_manager.get_waiting_recipes()
        
        for i, recipe in enumerate(waiting_recipes):
            recipe_ingredients = set(recipe.kitchen_object_so_list)
            if plate_ingredients == recipe_ingredients:
                self._handle_successful_delivery(i, recipe.name)
                return
                
        self._handle_failed_delivery("不明なレシピ")

    def _handle_successful_delivery(self, recipe_index: int, recipe_name: str) -> None:
        """配達成功時の処理
        
        Args:
            recipe_index (int): 成功したレシピのインデックス
            recipe_name (str): レシピ名
        """
        self._recipe_manager.remove_waiting_recipe(recipe_index)
        self._recipe_manager.increment_successful_recipes()
        self._event_manager.trigger_success(recipe_name)

    def _handle_failed_delivery(self, recipe_name: str) -> None:
        """配達失敗時の処理
        
        Args:
            recipe_name (str): レシピ名
        """
        print("一致するレシピがありません。配達失敗。")
        self._event_manager.trigger_failure(recipe_name)

    def update(self) -> None:
        """定期的な更新処理"""
        if self._time_provider.now() > self._last_recipe_spawn_time + self._recipe_spawn_time_max:
            self._last_recipe_spawn_time = self._time_provider.now()
            # レシピの生成ロジックをここに実装

    def get_successful_recipes_amount(self) -> int:
        """成功したレシピの数を取得する"""
        return self._recipe_manager.get_successful_recipes_amount()

    def get_waiting_recipe_so_list(self) -> List[RecipeSO]:
        """待機中のレシピリストを取得する"""
        return self._recipe_manager.get_waiting_recipes()
