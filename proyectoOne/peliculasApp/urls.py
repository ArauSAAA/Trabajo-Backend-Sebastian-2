from django.urls import path
from . import views

urlpatterns = [
    path('index/', views.index, name="my_index"),
    path('login/', views.login, name="my_login"),
    path('informacion/', views.informacion, name="my_info"),
]