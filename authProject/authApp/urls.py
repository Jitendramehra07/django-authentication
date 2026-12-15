from django.urls import path
from . import views


urlpatterns=[
    path('',views.home,name="home"),
    path('register/',views.register_view,name="register"),
    path('login/',views.login_View,name="login"),
    path('logout/',views.logout_View,name="logout"),
    path('dashboard/',views.dashboard_view,name="dashboard"),
]