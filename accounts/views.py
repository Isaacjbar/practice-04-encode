import json

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .models import User


# ── Page views (serve HTML) ──────────────────────────────────────────────

def login_page(request):
    if request.user.is_authenticated:
        return redirect("accounts:user_list_page")
    return render(request, "accounts/login.html")


@login_required
def user_list_page(request):
    return render(request, "accounts/user_list.html")


@login_required
def user_form_page(request, user_id=None):
    context = {"user_id": user_id} if user_id else {}
    return render(request, "accounts/user_form.html", context)


# ── API views (encrypted JSON) ──────────────────────────────────────────

def _get_data(request):
    """Get decrypted data from middleware or raw body."""
    return getattr(request, "decrypted_data", json.loads(request.body))


@csrf_exempt
@require_http_methods(["POST"])
def login_api(request):
    data = _get_data(request)
    user = authenticate(
        request,
        username=data.get("username", ""),
        password=data.get("password", ""),
    )
    if user is not None:
        login(request, user)
        return JsonResponse({"success": True, "message": "Login exitoso"})
    return JsonResponse(
        {"success": False, "message": "Credenciales invalidas"}, status=401
    )


@csrf_exempt
@login_required
def logout_api(request):
    logout(request)
    return JsonResponse({"success": True})


@csrf_exempt
@login_required
def user_list_api(request):
    users = User.objects.all().values(
        "id", "username", "email", "first_name", "last_name", "phone", "is_active"
    )
    return JsonResponse({"users": list(users)})


@csrf_exempt
@login_required
def user_detail_api(request, user_id):
    user = get_object_or_404(User, id=user_id)
    return JsonResponse({
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "phone": user.phone,
    })


@csrf_exempt
@login_required
@require_http_methods(["POST"])
def user_create_api(request):
    data = _get_data(request)
    if User.objects.filter(username=data["username"]).exists():
        return JsonResponse(
            {"success": False, "message": "El usuario ya existe"}, status=400
        )
    user = User.objects.create_user(
        username=data["username"],
        password=data["password"],
        email=data.get("email", ""),
        first_name=data.get("first_name", ""),
        last_name=data.get("last_name", ""),
    )
    if data.get("phone"):
        user.phone = data["phone"]
        user.save()
    return JsonResponse({"success": True, "user_id": user.id})


@csrf_exempt
@login_required
@require_http_methods(["POST"])
def user_update_api(request, user_id):
    user = get_object_or_404(User, id=user_id)
    data = _get_data(request)
    user.email = data.get("email", user.email)
    user.first_name = data.get("first_name", user.first_name)
    user.last_name = data.get("last_name", user.last_name)
    user.phone = data.get("phone", user.phone)
    if data.get("password"):
        user.set_password(data["password"])
    user.save()
    return JsonResponse({"success": True})


@csrf_exempt
@login_required
@require_http_methods(["POST"])
def user_delete_api(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return JsonResponse({"success": True})
