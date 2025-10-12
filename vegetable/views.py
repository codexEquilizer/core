from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required(login_url="/login/")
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


def login_page(request):
    if request.method == "POST":
        data = request.POST
        username = data.get("username")
        password = data.get("password")

        if not User.objects.filter(username=username).exists():
            messages.error(request, "Invalid username! User does not exist")
            return redirect("/login/")

        user = authenticate(request, username=username, password=password)
        if user is None:
            messages.error(request, "Invalid password")
            return redirect("/login/")
        else:
            login(request, user)
            return redirect("/recipes/")

    return render(request, "login.html", context={"page": "User Login"})


def logout_page(request):
    logout(request)
    return redirect("/login/")


def register(request):
    if request.method == "POST":
        data = request.POST
        first_name = data.get("first_name")
        last_name = data.get("last_name")
        username = data.get("username")
        password = data.get("password")

        user = User.objects.filter(username=username)

        if user.exists():
            messages.info(request, "Username already taken.")
            return redirect("/register/")

        user = User.objects.create(
            first_name=first_name,
            last_name=last_name,
            username=username,
        )
        user.set_password(password)
        user.save()
        messages.success(request, "Account created Successfully!")

        return redirect("/login/")

    return render(request, "register.html", context={"page": "User Register"})
