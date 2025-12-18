from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import uuid

class DeviceAuthorization(models.Model):
    device_code = models.UUIDField(default=uuid.uuid4, unique=True)
    user_code = models.CharField(max_length=8, unique=True)
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)
    is_approved = models.BooleanField(default=False)
    expires_at = models.DateTimeField()

    def is_expired(self):
        return timezone.now() > self.expires_at
