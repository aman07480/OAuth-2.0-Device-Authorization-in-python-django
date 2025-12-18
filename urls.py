from django.urls import path
from .views import DeviceCodeView, DeviceVerifyView, DeviceTokenView

urlpatterns = [
    path("oauth/device/code/", DeviceCodeView.as_view()),
    path("oauth/device/verify/", DeviceVerifyView.as_view()),
    path("oauth/device/token/", DeviceTokenView.as_view()),
]
