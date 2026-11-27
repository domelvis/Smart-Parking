from rest_framework.views import APIView
from rest_framework.response import Response

class PaymentView(APIView):
    def post(self, request):
        return Response({'status': 'not_implemented'})
