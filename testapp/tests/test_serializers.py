from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        pass

    def test_calculation_serializer_valid_data(self):
        """Test CalculationSerializer with valid data."""
        data = {
            'num1': 20.0,
            'num2': 8.5,
            'operation': 'multiply',
            'result': 170.0
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        validated_data = serializer.validated_data
        self.assertEqual(validated_data['num1'], 20.0)
        self.assertEqual(validated_data['num2'], 8.5)
        self.assertEqual(validated_data['operation'], 'multiply')
        self.assertEqual(validated_data['result'], 170.0)

    def test_calculation_serializer_invalid_data(self):
        """Test CalculationSerializer with invalid data."""
        data = {
            'num1': 'invalid',
            'num2': 8.5,
            'operation': 'multiply',
            'result': 170.0
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)

    def test_calculation_serializer_create(self):
        """Test CalculationSerializer create method."""
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': 'add',
            'result': 15.0,
        }
        serializer = CalculationSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        calculation = serializer.save()

        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.0)