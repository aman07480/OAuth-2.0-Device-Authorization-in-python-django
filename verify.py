import random, string
from datetime import timedelta
from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import DeviceAuthorization

class DeviceCodeView(APIView):
    def post(self, request):
        user_code = ''.join(random.choices(string.ascii_uppercase, k=6))

        record = DeviceAuthorization.objects.create(
            user_code=user_code,
            expires_at=timezone.now() + timedelta(minutes=10)
        )

        return Response({
            "device_code": str(record.device_code),
            "user_code": record.user_code,
            "verification_url": "https://example.com/device",
            "interval": 5
        })
