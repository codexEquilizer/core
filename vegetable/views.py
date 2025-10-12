from django.shortcuts import render, redirect
from .models import *


# Create your views here.
def recipes(request):
    if request.method == "POST":
        # bringing frontend value to backend
        data = request.POST  # for getting text data
        recipe_image = request.FILES.get("recipe_image")  # for getting file data
        recipe_name = data.get("recipe_name")
        recipe_description = data.get("recipe_description")

        print(recipe_name)
        print(recipe_description)
        print(recipe_image)

        # Adding data to the backend db
        Recipe.objects.create(
            recipe_name=recipe_name,
            recipe_description=recipe_description,
            recipe_image=recipe_image,
        )
        return redirect("/recipes/")

    queryset = Recipe.objects.all()

    searchRecipeVal = request.GET.get("search")
    if searchRecipeVal:
        queryset = queryset.filter(recipe_name__icontains=searchRecipeVal)

    context = {"recipesData": queryset}

    return render(request, "recipies.html", context)


def delete_recipe(request, id):
    print("Deleted", id)
    queryset = Recipe.objects.get(id=id)
    queryset.delete()
    return redirect("/recipes/")


def update_recipe(request, id):
    queryset = Recipe.objects.get(id=id)
    if request.method == "POST":
        data = request.POST
        recipe_image = request.FILES.get("recipe_image")
        recipe_name = data.get("recipe_name")
        recipe_description = data.get("recipe_description")

        queryset.recipe_name = recipe_name
        queryset.recipe_description = recipe_description
        if recipe_image:
            queryset.recipe_image = recipe_image

        queryset.save()
        return redirect("/recipes/")

    context = {"recipeData": queryset}
    return render(request, "update_recipe.html", context)


def login(request):
    return render(request, "login.html")


def register(request):
    return render(request, "register.html")
