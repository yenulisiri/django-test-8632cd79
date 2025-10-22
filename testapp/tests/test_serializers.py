from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.valid_data = {
            'num1': 10.0,
            'num2': 5.0,
            'operator': '+'
        }
        self.invalid_data_non_numeric = {
            'num1': 10.0,
            'num2': 'invalid',
            'operator': '+'
        }
        self.invalid_data_missing = {
            'num1': 10.0,
            'operator': '+'
        }
    
    def test_serializer_valid_data(self):
        serializer = CalculationSerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.result, 15.0)
            
    def test_serializer_invalid_data_non_numeric(self):
        serializer = CalculationSerializer(data=self.invalid_data_non_numeric)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num2', serializer.errors)

    def test_serializer_invalid_data_missing(self):
        serializer = CalculationSerializer(data=self.invalid_data_missing)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num2', serializer.errors)

    def test_serializer_division_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operator': '/'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], "Division by zero is not allowed.")
    
    def test_serializer_create_method(self):
            serializer = CalculationSerializer(data=self.valid_data)
            serializer.is_valid(raise_exception=True)  # Ensure data is valid
            calculation = serializer.create(serializer.validated_data)

            self.assertEqual(calculation.num1, 10.0)
            self.assertEqual(calculation.num2, 5.0)
            self.assertEqual(calculation.operator, '+')
            self.assertEqual(calculation.result, 15.0)