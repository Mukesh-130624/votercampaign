from django.urls import path
from .views import save_to_excel

urlpatterns = [
    path("save/", save_to_excel, name="save_to_excel"),
]
