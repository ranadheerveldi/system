from django.shortcuts import render
#from rest_framework.decorators import api_view
#from rest_framework.response import Response
from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer



class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

"""@api_view(['POST'])
def student_list(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)
"""