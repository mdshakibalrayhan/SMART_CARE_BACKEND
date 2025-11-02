from django.shortcuts import render
from rest_framework import viewsets
from .models import Doctor,Designation,Specialization,AvailableTime,Review
from .serializers import DoctorSerializers,DesignationSerializers,SpecializationSerializers,AvailableTimeSerializers,ReviewSerializers
from rest_framework.permissions import IsAuthenticated,BasePermission,IsAuthenticatedOrReadOnly
# Create your views here.

class DoctorViewset(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializers


class DesignationViewset(viewsets.ModelViewSet):
    queryset = Designation.objects.all()
    serializer_class = DesignationSerializers


class SpecializationViewset(viewsets.ModelViewSet):
    queryset = Specialization.objects.all()
    serializer_class = SpecializationSerializers

class AvailableTimeViewset(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = AvailableTime.objects.all()
    serializer_class = AvailableTimeSerializers

class ReviewViewset(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers