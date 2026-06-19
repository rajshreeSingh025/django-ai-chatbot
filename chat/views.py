from django.shortcuts import render
from django.http import JsonResponse
import json
from google import genai
from django.contrib.auth import login, logout, authenticate
from django.shortcuts import redirect
from .forms import RegisterForm
from django.contrib.auth import authenticate, login

# Replace with your AQ key
client = genai.Client(api_key="gemmi key")


def home(request):
    return render(request, "chat/index.html")


def chatbot(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            message = data.get("message", "")

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=message
            )

            return JsonResponse({
                "response": response.text
            })

        except Exception as e:
            return JsonResponse({
                "response": f"Error: {str(e)}"
            })

    return JsonResponse({
        "response": "Invalid request"
    })


# def register_view(request):
#     return render(request, "chat/register.html")


# def logout_view(request):
#     return render(request, "chat/index.html")
def register_view(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)

            user.set_password(
                form.cleaned_data["password"]
            )

            user.save()

            login(request, user)

            return redirect("home")

    else:

        form = RegisterForm()

    return render(
        request,
        "chat/register.html",
        {"form": form}
    )


def logout_view(request):

    logout(request)

    return redirect("home")
def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("home")

    return render(
        request,
        "chat/login.html"
    )