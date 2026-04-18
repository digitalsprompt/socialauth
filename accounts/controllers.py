from rest_framework.decorators import api_view
from rest_framework.response import Response

from .serializers import SignupSerializer


@api_view(["POST"])
def signup(request):
    serializer = SignupSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            {"error": "Validation failed.", "details": serializer.errors},
            status=400,
        )

    user = serializer.save()
    return Response(
        {
            "message": "User created.",
            "user": {"id": user.id, "username": user.username, "email": user.email},
        },
        status=201,
    )
