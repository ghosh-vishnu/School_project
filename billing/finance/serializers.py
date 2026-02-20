from rest_framework import serializers
from .models import Transaction


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'
from .models import Amount

class AmountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Amount
        fields = '__all__'
