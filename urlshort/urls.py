from django.urls import path
from . import views

urlpatterns=[
    path("",views.home,name="home"),
    path("result/<str:code>/",views.result,name="result"),
    path("direction/<str:code>/",views.direction,name="direction"),
    path("history/",views.history,name="history"),
]