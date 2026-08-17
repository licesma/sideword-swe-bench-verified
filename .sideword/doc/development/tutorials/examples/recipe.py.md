---
style: plain
---

## RecipeDirective {doc}
A custom directive that describes a recipe.

## IngredientIndex {doc}
A custom index that creates an ingredient matrix.

## IngredientIndex.generate#for:recipe_name, ingredients in recipe_ingredients.items() {lead}
flip from recipe_ingredients to ingredient_recipes

## IngredientIndex.generate#for:ingredient, recipe_names in ingredient_recipes.items() {lead}
convert the mapping of ingredient to recipes to produce the expected
output, shown below, using the ingredient name as a key to group

name, subtype, docname, anchor, extra, qualifier, description

## IngredientIndex.generate#assign:content~2 {lead}
convert the dict to the sorted list of tuples expected

## RecipeIndex {doc}
A custom index that creates an recipe matrix.

## RecipeIndex.generate#assign:recipes~1 {lead}
sort the list of recipes in alphabetical order

## RecipeIndex.generate#for:_name, dispname, typ, docname, anchor, _priority in recipes {lead}
generate the expected output, shown below, from the above using the
first letter of the recipe as a key to group thing

name, subtype, docname, anchor, extra, qualifier, description

## RecipeIndex.generate#assign:content~2 {lead}
convert the dict to the sorted list of tuples expected

## RecipeDomain.initial_data#key:recipes {trail}
object list

## RecipeDomain.initial_data#key:recipe_ingredients {trail}
name -> object

## RecipeDomain.add_recipe {doc}
Add a new recipe to the domain.

## RecipeDomain.add_recipe#call:self.data['recipes'].append {lead}
name, dispname, type, docname, anchor, priority
