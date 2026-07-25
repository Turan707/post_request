from django.urls import path
from .views import(
    LaptopAPIView
)

urlpatterns = [
    path(
        'api/laptops/', LaptopAPIView.as_view()
    )
]
