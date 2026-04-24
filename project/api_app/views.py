from django.shortcuts import render
from . models import Students
from rest_framework.decorators import api_view
from rest_framework.response import Response
from . serializers import StudentSerializers
from rest_framework import status

# Create your views here.
@api_view(['GET'])
def student(request ):
    
    if request.method == 'GET':
        student = Students.objects.all()
        serializer = StudentSerializers(student,many=True)
        return Response(serializer.data,status=status.HTTP_400_BAD_REQUEST) 
