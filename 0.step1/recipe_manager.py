from dataclasses import dataclass, field
from typing import List
from recipe_so import RecipeSO # type: ignore

@dataclass
class RecipeManager:
    """レシピの管理を担当するクラス"""
    _recipe_list: List[RecipeSO] = field(default_factory=list)
    _waiting_recipe_so_list: List[RecipeSO] = field(default_factory=list)
    _successful_recipes_amount: int = 0
    
    def add_recipe(self, recipe: RecipeSO) -> None:
        """新しいレシピを追加する"""
        self._recipe_list.append(recipe)
    
    def add_waiting_recipe(self, recipe: RecipeSO) -> None:
        """待機中のレシピを追加する"""
        self._waiting_recipe_so_list.append(recipe)
    
    def remove_recipe(self, recipe: RecipeSO) -> None:
        """レシピを削除する"""
        self._recipe_list.remove(recipe)
        
    def remove_waiting_recipe(self, index: int) -> RecipeSO:
        """待機中のレシピを削除して返す"""
        return self._waiting_recipe_so_list.pop(index)
    
    def get_waiting_recipes(self) -> List[RecipeSO]:
        """待機中のレシピリストを取得する"""
        return self._waiting_recipe_so_list
    
    def get_successful_recipes_amount(self) -> int:
        """成功したレシピの数を取得する"""
        return self._successful_recipes_amount
    
    def increment_successful_recipes(self) -> None:
        """成功したレシピの数を増やす"""
        self._successful_recipes_amount += 1
