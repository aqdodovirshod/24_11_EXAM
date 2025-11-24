from django.urls import path
from accounts.views import RegisterAPIView, LoginAPIView, LogoutAPIView, RefreshAPIView

urlpatterns = [
    path("register/", RegisterAPIView.as_view()),
    path("login/", LoginAPIView.as_view()),
    path("refresh/", RefreshAPIView.as_view()),
    path("logout/", LogoutAPIView.as_view()),
]