from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.


def home(request):
    # return HttpResponse("<h1>Welcome to django! This is a home page</h1>")

    people = [
        {"name": "Abhijeet Gupta", "age": 25},
        {"name": "Sourav Dutta", "age": 16},
        {"name": "Amit Kumar", "age": 30},
        {"name": "Mohit Singh", "age": 12},
        {"name": "Amitabh Bachan", "age": 63},
    ]

    vegetables = ["pumpkin", "carrot", "spinech"]

    text = """Lorem ipsum dolor sit amet consectetur adipisicing elit. Voluptatem non
      autem rem vero, voluptas officia animi blanditiis nobis alias cum fugiat
      eveniet molestias facilis omnis incidunt ratione dolores similique!
      Voluptatibus. Magni molestias, quibusdam repellat molestiae autem natus,
      blanditiis sapiente harum consectetur et repellendus porro perspiciatis
      sed ipsam vero facilis nobis unde nemo voluptatibus voluptate praesentium!
      Unde temporibus inventore amet ea."""

    return render(
        request,
        "home-template/index.html",
        context={
            "page": "Django 2025 tutorial",
            "people": people,
            "text": text,
            "vegetables": vegetables,
        },
    )


def success_page(request):
    print("*" * 10)
    return HttpResponse("<h2>This is a suceess page</h2>")


def about(request):
    context = {"page": "About"}
    return render(request, "home-template/about.html", context)


def contact(request):
    context = {"page": "Contact"}
    return render(request, "home-template/contact.html", context)
