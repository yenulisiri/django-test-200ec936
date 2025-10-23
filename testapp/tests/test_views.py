from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)

    def test_calculate_add_positive_numbers(self):
        """FR-001-POS-001: Perform Standard Floating-Point Addition and Persist Result"""
        url = reverse('calculate')
        data = {'num1': 5.5, 'num2': 3.2, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 5.5)
        self.assertEqual(response.data['num2'], 3.2)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 8.7)

    def test_calculate_add_negative_numbers(self):
        """FR-001-POS-002: Add Floating-Point Numbers Including Negative Values and Zero"""
        url = reverse('calculate')
        data = {'num1': -10.5, 'num2': 7.0, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], -10.5)
        self.assertEqual(response.data['num2'], 7.0)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], -3.5)


    def test_calculate_add_non_numeric_operand(self):
        """FR-001-NEG-001: Reject Addition Request with Non-Numeric Operand"""
        url = reverse('calculate')
        data = {'num1': 10.0, 'num2': 'not_a_number', 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])
        self.assertEqual(Calculation.objects.count(), 0)


    def test_calculate_add_missing_operand(self):
        """FR-001-NEG-002: Reject Addition Request with Missing Required Operand"""
        url = reverse('calculate')
        data = {'num1': 15.0, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Missing parameters", response.data['error'])
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculate_subtract_positive_numbers(self):
        """SUB-POS-001: Perform standard floating-point subtraction and persist result"""
        url = reverse('calculate')
        data = {'num1': 100.5, 'num2': 25.0, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 100.5)
        self.assertEqual(response.data['num2'], 25.0)
        self.assertEqual(response.data['operation'], 'subtract')
        self.assertEqual(response.data['result'], 75.5)

    def test_calculate_subtract_negative_numbers(self):
        """SUB-POS-002: Handle subtraction involving negative operands and zero, and persist result"""
        url = reverse('calculate')
        data = {'num1': -50.0, 'num2': -100.5, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], -50.0)
        self.assertEqual(response.data['num2'], -100.5)
        self.assertEqual(response.data['operation'], 'subtract')
        self.assertEqual(response.data['result'], 50.5)

    def test_calculate_subtract_non_numeric_operand(self):
        """SUB-NEG-001: Reject subtraction request with non-numeric operands"""
        url = reverse('calculate')
        data = {'num1': 'invalid_number', 'num2': 10.0, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculate_subtract_missing_operand(self):
        """SUB-NEG-002: Reject subtraction request with missing required operand"""
        url = reverse('calculate')
        data = {'num1': 50.0, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Missing parameters", response.data['error'])
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculate_multiply_positive_numbers(self):
        """P-FR-003-001: Successfully calculate and persist product for valid floats"""
        url = reverse('calculate')
        data = {'num1': 10.5, 'num2': 2.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.5)
        self.assertEqual(response.data['num2'], 2.0)
        self.assertEqual(response.data['operation'], 'multiply')
        self.assertEqual(response.data['result'], 21.0)

    def test_calculate_multiply_zero_and_negative(self):
        """P-FR-003-002: Calculate and persist product involving zero and negative float"""
        url = reverse('calculate')
        data = {'num1': -5.5, 'num2': 0.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], -5.5)
        self.assertEqual(response.data['num2'], 0.0)
        self.assertEqual(response.data['operation'], 'multiply')
        self.assertEqual(response.data['result'], 0.0)

    def test_calculate_multiply_non_numeric_operand(self):
        """N-FR-003-001: Reject non-floating-point operand for multiplication"""
        url = reverse('calculate')
        data = {'num1': 'invalid', 'num2': 2.5, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculate_multiply_missing_operand(self):
        """N-FR-003-002: Reject multiplication request with missing required operand"""
        url = reverse('calculate')
        data = {'num1': 15.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Missing parameters", response.data['error'])
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculate_divide_positive_numbers(self):
        """FR-004-POS-001: Perform standard floating-point division and persist quotient"""
        url = reverse('calculate')
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.0)
        self.assertEqual(response.data['num2'], 2.0)
        self.assertEqual(response.data['operation'], 'divide')
        self.assertEqual(response.data['result'], 5.0)

    def test_calculate_divide_negative_numbers(self):
        """FR-004-POS-002: Perform floating-point division with negative dividend and persist quotient"""
        url = reverse('calculate')
        data = {'num1': -7.5, 'num2': 2.5, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], -7.5)
        self.assertEqual(response.data['num2'], 2.5)
        self.assertEqual(response.data['operation'], 'divide')
        self.assertEqual(response.data['result'], -3.0)

    def test_calculate_divide_by_zero(self):
        """FR-004-NEG-001: Reject division by zero and prevent state change"""
        url = reverse('calculate')
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Cannot divide by zero", response.data['error'])
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculate_divide_non_numeric_operand(self):
        """FR-004-NEG-002: Reject non-numeric input for division operands"""
        url = reverse('calculate')
        data = {'num1': 'invalid', 'num2': 5.0, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", response.data['error'])
        self.assertEqual(Calculation.objects.count(), 0)

    def test_get_result_endpoint(self):
        """Test getting the current result."""
        url = reverse('get_result')
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_clear_endpoint(self):
        """Test clearing the calculator."""
        url = reverse('clear')
        response = self.client.post(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['message'], "Calculator cleared")

    def test_calculation_list_get(self):
        """Test GET request to CalculationList."""
        url = reverse('calculation-list')
        Calculation.objects.create(num1=1.0, num2=2.0, operation='add', result=3.0)
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['num1'], 1.0)

    def test_calculation_list_post_valid(self):
        """Test POST request to CalculationList with valid data."""
        url = reverse('calculation-list')
        data = {'num1': 4.0, 'num2': 5.0, 'operation': 'multiply', 'result': 20.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(Calculation.objects.get().result, 20.0)

    def test_calculation_list_post_invalid(self):
        """Test POST request to CalculationList with invalid data."""
        url = reverse('calculation-list')
        data = {'num1': 'invalid', 'num2': 5.0, 'operation': 'multiply', 'result': 20.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_detail_get(self):
        """Test GET request to CalculationDetail."""
        calculation = Calculation.objects.create(num1=6.0, num2=7.0, operation='subtract', result=-1.0)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -1.0)

    def test_calculation_detail_put_valid(self):
        """Test PUT request to CalculationDetail with valid data."""
        calculation = Calculation.objects.create(num1=8.0, num2=9.0, operation='add', result=17.0)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {'num1': 10.0, 'num2': 11.0, 'operation': 'add', 'result': 21.0}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 21.0)
        calculation.refresh_from_db()
        self.assertEqual(calculation.result, 21.0)

    def test_calculation_detail_put_invalid(self):
        """Test PUT request to CalculationDetail with invalid data."""
        calculation = Calculation.objects.create(num1=12.0, num2=13.0, operation='add', result=25.0)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {'num1': 'invalid', 'num2': 11.0, 'operation': 'add', 'result': 21.0}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        calculation.refresh_from_db()
        self.assertEqual(calculation.result, 25.0)

    def test_calculation_detail_delete(self):
        """Test DELETE request to CalculationDetail."""
        calculation = Calculation.objects.create(num1=14.0, num2=15.0, operation='subtract', result=-1.0)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)