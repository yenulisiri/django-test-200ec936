from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        pass

    def test_calculation_model_creation(self):
        """Test creating a Calculation model instance."""
        calculation = Calculation.objects.create(
            num1=10.5,
            num2=5.2,
            operation='add',
            result=15.7
        )
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 5.2)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.7)
        self.assertIsNotNone(calculation.created_at)

    def test_calculation_model_str_method(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation.objects.create(
            num1=7.8,
            num2=2.1,
            operation='subtract',
            result=5.7
        )
        expected_string = "7.8 subtract 2.1 = 5.7"
        self.assertEqual(str(calculation), expected_string)