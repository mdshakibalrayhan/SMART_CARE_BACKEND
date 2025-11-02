from rest_framework.routers import DefaultRouter
from django.urls import path,include
from .views import ServicesViewset
router = DefaultRouter()

router.register('',ServicesViewset)
urlpatterns = [
    path('',include(router.urls)),
]
