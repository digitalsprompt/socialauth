from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import SignupSerializer

@api_view(['POST'])
def signup(request):
    s = SignupSerializer(data=request.data)
    if s.is_valid():
        s.save()
        return Response({"message":"User created"}, status=201)
    return Response(s.errors, status=400)
