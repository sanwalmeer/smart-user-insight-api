from django.shortcuts import render
from django.http import JsonResponse

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.views.decorators.csrf import csrf_exempt
from .models import UserProfile


# -----------------------------
# LOGIN PAGE
# -----------------------------
def login_page(request):
    return render(request, "login.html")


# -----------------------------
# SIGNUP API
# -----------------------------
@csrf_exempt
def signup_user(request):

    if request.method != "POST":
        return JsonResponse({
            "status": "error",
            "message": "Only POST method is allowed"
        }, status=405)

    username = request.POST.get("username")
    password = request.POST.get("password")
    email = request.POST.get("email")
    age = request.POST.get("age")
    gender = request.POST.get("gender")

    # convert age safely
    try:
        age = int(age) if age else None
    except:
        age = None

    if User.objects.filter(username=username).exists():
        return JsonResponse({
            "status": "error",
            "message": "Username already exists"
        }, status=400)

    user = User.objects.create_user(
        username=username,
        password=password,
        email=email
    )

    UserProfile.objects.create(
        username=username,
        email=email,
        age=age,
        gender=gender
    )

    return JsonResponse({
        "status": "success",
        "message": "User created successfully"
    })
# -----------------------------
# LOGIN API
# -----------------------------
@csrf_exempt
def login_user(request):

    if request.method != "POST":
        return JsonResponse({
            "status": "error",
            "message": "Only POST method allowed"
        }, status=405)

    username = request.POST.get("username")
    password = request.POST.get("password")

    user = authenticate(request, username=username, password=password)

    if user:
        login(request, user)
        return JsonResponse({
            "status": "success",
            "message": "Login successful",
            "user": username
        })

    return JsonResponse({
        "status": "error",
        "message": "Invalid credentials"
    }, status=401)

# -----------------------------
# SMART INSIGHT API
# -----------------------------
def user_insight(request):

    username = request.GET.get("username")

    try:
        user = UserProfile.objects.get(username=username)

        if user.age is None:
            insight = "No age data available"

        elif user.age < 18:
            insight = "Student Profile 🎓"

        elif 18 <= user.age <= 30:
            insight = "Young Professional 💼"

        else:
            insight = "Experienced Individual 👨‍💼"

        return JsonResponse({
            "status": "success",
            "username": user.username,
            "email": user.email,
            "age": user.age,
            "gender": user.gender,
            "insight": insight
        })

    except UserProfile.DoesNotExist:
        return JsonResponse({
            "status": "error",
            "message": "User not found"
        }, status=404)
    
    