from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer
from rest_framework.decorators import api_view
from rest_framework import permissions

class Calculator:
    def __init__(self):
        self.result = 0.0

    def add(self, a: float, b: float) -> float:
        self.result = a + b
        return self.result

    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        return self.result

    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        return self.result

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        self.result = a / b
        return self.result

    def get_result(self) -> float:
        return self.result

    def clear(self):
        self.result = 0.0


@api_view(['POST'])
def calculate(request):
    num1 = request.data.get('num1')
    num2 = request.data.get('num2')
    operation = request.data.get('operation')

    if not all([num1, num2, operation]):
        return Response({"error": "Missing parameters"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        num1 = float(num1)
        num2 = float(num2)
    except ValueError:
        return Response({"error": "Invalid number format"}, status=status.HTTP_400_BAD_REQUEST)

    calculator = Calculator()
    try:
        if operation == 'add':
            result = calculator.add(num1, num2)
        elif operation == 'subtract':
            result = calculator.subtract(num1, num2)
        elif operation == 'multiply':
            result = calculator.multiply(num1, num2)
        elif operation == 'divide':
            result = calculator.divide(num1, num2)
        else:
            return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)
    except ValueError as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    calculation = Calculation(num1=num1, num2=num2, operation=operation, result=result)
    serializer = CalculationSerializer(calculation)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_result(request):
    calculator = Calculator()
    return Response({"result": calculator.get_result()}, status=status.HTTP_200_OK)

@api_view(['POST'])
def clear(request):
    calculator = Calculator()
    calculator.clear()
    return Response({"message": "Calculator cleared"}, status=status.HTTP_200_OK)

class CalculationList(APIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    def get(self, request):
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CalculationDetail(APIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    def get_object(self, pk):
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            raise status.HTTP_404_NOT_FOUND

    def get(self, request, pk):
        calculation = self.get_object(pk)
        serializer = CalculationSerializer(calculation)
        return Response(serializer.data)

    def put(self, request, pk):
        calculation = self.get_object(pk)
        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        calculation = self.get_object(pk)
        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)