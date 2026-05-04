# Write your solution to exercise 3 here
from pathlib import Path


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
        if self.recipe_by_name(recipe.name) != None:
            print("Recipe already exists")
            return False
        else:
            self.__recipe_book.append(recipe)
            print(f"Added recipe {recipe.name}")
            return True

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

class RecipeBookApplication:
    RECIPES_FILE = Path("recipes.txt")
    def __init__(self):
        self.__recipebook = RecipeBook()
        
        if not RecipeBookApplication.RECIPES_FILE.exists():
            RecipeBookApplication.RECIPES_FILE.touch()  


    def help(self):
        print("Commands:"+"\n"+
        "0 exit\n"+
        "1 add recipe\n"+
        "2 remove recipe\n"+
        "3 search recipe by name\n"+
        "4 search recipe by preparation time\n"+
        "5 return all recipes\n"+
        "6 clear memory")
    
    def execute(self):
        self.help()
        while True:
            print("")
            command = input("command: ")
            if command == "0":
                break
            elif command == "1":
                try:
                    name = input("Enter recipe name: ")
                    ingredients = input("Enter recipe ingredients separated by comma: ")
                    time = int(input("Enter recipe cooktime (min): "))
                    instructions = input("Enter recipe instructions: ")
                    if self.__recipebook.add_recipe(Recipe(name, ingredients.split(','), time, instructions)):
                        with RecipeBookApplication.RECIPES_FILE.open("a", encoding="utf-8") as f:
                            # Chicken;Chicken,Salt;15;Fry the chicken. Add salt.
                            f.write(f"{name};{ingredients};{time};{instructions}")

                except (IndexError,ValueError,TypeError) :
                    print("erroneous input")

            elif command == "2":
                name = input("Enter name of recipe to remove: ")
                recipe = self.__recipebook.recipe_by_name(name)
                if recipe != None:
                    self.__recipebook.remove_recipe(recipe)
                    print(f"Removed recipe {name}")
                    with RecipeBookApplication.RECIPES_FILE.open("a", encoding="utf-8") as f:
                        # Chicken;Chicken,Salt;15;Fry the chicken. Add salt.
                        f.write(f"{recipe.name};{", ".join(recipe.ingredients)};{recipe.time};{recipe.instructions}")

                else:
                    print(f"No recipe found with name {name}")
            elif command == "3":
                name = input("Enter recipe name to search: ")
                recipe = self.__recipebook.recipe_by_name(name)
                print(recipe)


            elif command == "4":
                time = input("Enter the preparation time of the recipe you're looking for (min): ")
                recipe = self.__recipebook.recipes_within_time(time)
                print(f"Found recipes with preparation time {time} min:")
                print(recipe)

            elif command == "5":
                recipes = self.__recipebook.all_recipes()
                if len(recipes) != 0:
                    print("Found recipes:")
                    for recipe in recipes:
                        print(recipe)
                else:
                    print("No recepes found")


            elif command == "6":
                for recipe in self.__recipebook.all_recipes():
                    self.__recipebook.remove_recipe(recipe)
                if len(self.__recipebook.all_recipes)==0:
                    print("Memory cleared")
            else:
                self.help()

    

app = RecipeBookApplication()
app.execute()