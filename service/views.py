from django.shortcuts import render
from rest_framework import viewsets
from .models import Services
from .serializers import ServicesSerializers
# Create your views here.

class ServicesViewset(viewsets.ModelViewSet):
    queryset = Services.objects.all()
    serializer_class = ServicesSerializers