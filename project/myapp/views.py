from django.shortcuts import render
from django.http import HttpResponse
from django.urls import path

# Create your views here.

def request_info(request):
    method = request.META['REQUEST_METHOD']
    path = request.path
    ip = request.META['REMOTE_ADDR']
    user_agent = request.META["HTTP_USER_AGENT"]
    age = request.GET.get("age")
    name = request.GET.get("name")
    dictionary = {'name': name, 'age': age}

    return HttpResponse(f"""
        Метод запроса: {method}
        Путь запроса: {path}
        IP-адрес: {ip}
        User-agent: {user_agent}
        Get-параметры: {dictionary}
    """)


def user_profile(request, username, id):
    return HttpResponse(f"Пользователь {username}. Пост номер {id}")

def greet(request, name = "Пользователь", message = "Добро пожаловать!"):
    return HttpResponse(f"Привет, {name}! {message}")