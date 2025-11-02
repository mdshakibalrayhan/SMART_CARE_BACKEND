from rest_framework.routers import DefaultRouter
from django.urls import path,include
from .views import DoctorViewset,DesignationViewset,SpecializationViewset,AvailableTimeViewset,ReviewViewset
router = DefaultRouter()

router.register('list',DoctorViewset)
router.register('designation',DesignationViewset)
router.register('specializaion',SpecializationViewset)
router.register('available_time',AvailableTimeViewset)
router.register('review',ReviewViewset)

urlpatterns = [
    path('',include(router.urls)),
]
