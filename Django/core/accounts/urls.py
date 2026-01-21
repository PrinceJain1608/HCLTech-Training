from django.urls import path
from .views import login_view, register_view, table_view, logout_view

urlpatterns = [
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('table/', table_view, name='table'),
    path('logout/', logout_view, name='logout'),
]
