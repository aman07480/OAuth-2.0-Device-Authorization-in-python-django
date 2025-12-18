from rest_framework.exceptions import AuthenticationFailed

class DeviceTokenView(APIView):
    def post(self, request):
        device_code = request.data.get("device_code")

        try:
            record = DeviceAuthorization.objects.get(device_code=device_code)
        except DeviceAuthorization.DoesNotExist:
            raise AuthenticationFailed("Invalid device code")

        if record.is_expired():
            raise AuthenticationFailed("Expired device code")

        if not record.is_approved:
            return Response({"status": "pending"}, status=428)

        return Response({
            "access_token": f"access-{record.user.id}",
            "token_type": "Bearer"
        })
