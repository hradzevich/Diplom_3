import random as r
from data import Ingredients


# Возвращает случайное название ингредиента из списка INGREDIENTS
def random_ingredient():
    return r.choice(Ingredients.INGREDIENTS)

