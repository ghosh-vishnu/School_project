from rest_framework.response import Response
from .models import Transaction, Amount
from .serializers import TransactionSerializer,AmountSerializer
from rest_framework.decorators import api_view
@api_view(['GET', 'POST'])
def transaction_list(request):
    if request.method == 'GET':
        transactions = Transaction.objects.all()
        serializer = TransactionSerializer(transactions, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TransactionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
@api_view(['GET', 'POST'])
def amount_list(request):
    if request.method == 'GET':
        amounts = Amount.objects.all()
        serializer = AmountSerializer(amounts, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = AmountSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
# Create your views here.`
