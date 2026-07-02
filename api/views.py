from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import status
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.decorators import api_view 
from .models import Department, Salary, Employee
from .serializers import DepartmentSerializer, SalarySerializer, EmployeeSerializer

from rest_framework.views import APIView
# Create your views here.

def employeeList(request):
    return HttpResponse("Hello api")

@api_view(["GET", "POST"])
def departmentList(request):
    if request.method == "GET":
        departments = Department.objects.all()
        serializers = DepartmentSerializer(departments, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)


    elif request.method == "POST":
        serializers = DepartmentSerializer(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_201_CREATED)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def departmentDetails(request, pk):
    print("HI", pk)
    try:
        department = Department.objects.get(department_id=pk)
        print("Yes got ", department)
    except Department.DoesNotExist:
        return Response({"error":"department not found"}, status=status.HTTP_404_NOT_FOUND)
         
    #SIngle record sathi
    if request.method == "GET":
        serializers = DepartmentSerializer(department)
        return Response(serializers.data, status=status.HTTP_200_OK)
        

@api_view(["GET", "POST"])
def salary_list(request):
    if request.method == "GET":
        salary = Salary.objects.all()
        serializers = SalarySerializer(salary,  many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    elif request.method == "POST":
        serializers = SalarySerializer(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_201_CREATED)
        

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def salary_details(request, pk):
    try:
        salary = Salary.objects.get(pk=pk)
    except Salary.DoesNotExist:
        return Response({"error":"salary does not exists"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        serializer = SalarySerializer(salary)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = SalarySerializer(salary, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == "PATCH":
        serializer = SalarySerializer(salary, data=request.data, partial= True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        salary.delete()
        return Response(serializer.data, status=status.HTTP_204_NO_CONTENT)


class EmployeeListAPIView(APIView):
    def get(self, request):
        employee = Employee.objects.all()
        serializers = EmployeeSerializer(employee, many=True)
        return Response(serializers.data)
    
    def post(self, request):
        serializer =EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_201_CREATED)

        return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)
    
class EmplyeeDetailsView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer