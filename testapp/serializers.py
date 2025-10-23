from rest_framework import serializers
from .models import Calculation
from django.contrib.auth.models import User

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = '__all__'