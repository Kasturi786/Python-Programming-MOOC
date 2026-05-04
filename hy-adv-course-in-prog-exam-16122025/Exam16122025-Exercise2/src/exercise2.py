# Write your solution to exercise 2 here
class Recipe:
    def __init__(self, name: str, ingredients: list, time: int, instructions: str):
        self.__name = name
        self.__ingredients = ingredients
        self.__time = time
        self.__instructions = instructions
    
    @property
    def name(self):
        return self.__name
    
    @property
    def name(self):
        return self.__name
    
    @property
    def ingredients(self):
        return self.__ingredients
    
    @property
    def time(self):
        return self.__time
    
    @property
    def instructions(self):
        return self.__instructions
    
    @name.setter
    def name(self, name: str):
        if(isinstance(name, str) and len(name) >= 3):
            self.__name = name
    
    def __gt__(self, other):
        return self.time > other.time
    
    def __lt__(self, other):
        return self.time < other.time


    def __repr__(self):
        return f"Recipe(name='{self.name}', ingredients={self.ingredients}, time={self.time}, instructions='{self.instructions}')"
    

class RecipeBook:

    def __init__(self):
        self.__recipe_book = []

    def __str__(self):
        recipebook = f"RecipeBook:\n"
        for recipe in self.__recipe_book:
            recipebook = recipebook + str(recipe)+"\n"
        return recipebook
    
    def add_recipe(self, recipe: Recipe):
        self.__recipe_book.append(recipe)

    def remove_recipe(self, recipe: Recipe):
        if recipe in self.__recipe_book:
            self.__recipe_book.remove(recipe)
    
    def recipe_by_name(self, name: str):
        for recipe in self.__recipe_book:
            if recipe.name==name:
                return recipe
    
    def recipes_containing_ingredients(self, ingredients: list[str]):
        return [recipe for recipe in self.__recipe_book if set(recipe.ingredients).issuperset(set(ingredients))]
                
    
    def recipes_within_time(self, time: int):
        return [recipe for recipe in self.__recipe_book if recipe.time<=time]
    
    def recipes_with_all_ingredients(self, ingredients: list[str]):
        return [recipe for recipe in self.__recipe_book if set(recipe.ingredients).issubset(set(ingredients))]
    
    def all_recipes(self):
        return self.__recipe_book.copy()


if __name__ == "__main__":
    r1 = Recipe("Chicken", ["Chicken", "Salt"], 15, "Fry the chicken in a frying pan. Add salt.")
    r2 = Recipe("Caesar Salad", ["Lettuce", "Chicken", "Dressing"], 25, "Cook the chicken. Place lettuce on a plate. Add chicken. Add dressing.")
    r3 = Recipe("Blueberry Muffins", ["Flour", "Milk", "Sugar", "Blueberries"], 30, "Mix ingredients. Bake muffins at 180 degrees.")

    recipe_book = RecipeBook()
    recipe_book.add_recipe(r1)
    recipe_book.add_recipe(r2)    
    recipe_book.add_recipe(r3)
    print(recipe_book)
    print()

    chicken = recipe_book.recipe_by_name("Chicken")
    print("Recipe with search 'Chicken':", chicken)
    print("Recipe with search 'Risotto':", recipe_book.recipe_by_name("Risotto"))
    print()

    recipes_with_ingredients = recipe_book.recipes_containing_ingredients(["Chicken", "Dressing"])
    print("Recipes that contain the ingredients 'Chicken', 'Dressing':", recipes_with_ingredients)
    print()

    recipes_can_be_made_with = recipe_book.recipes_with_all_ingredients(["Chicken", "Salt", "Dressing", "Lettuce"])
    print("Recipes that can be made with ingredients 'Chicken', 'Salt', 'Dressing', and 'Lettuce':", recipes_can_be_made_with)

    print()
    within_time = recipe_book.recipes_within_time(20)
    print(within_time)
    print("Recipes whose only ingredient is water:", recipe_book.recipes_with_all_ingredients(["Water"]))
    print("Recipes that can be made in one minute:", recipe_book.recipes_within_time(1))
    print()
    print("All known recipes:")
    print(recipe_book.all_recipes())