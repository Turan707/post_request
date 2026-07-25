from rest_framework.views import APIView, Response, status
from .models import Laptop
from .serializers import LaptopSerializer



class LaptopAPIView(APIView):
    def get(self, request):
        laptops_list = Laptop.objects.order_by('-ram')
        
        
        if not laptops_list.exists():
            return Response(
                {
                    'message': 'No data found!'
                },
                status=status.HTTP_200_OK
            )
        serializer = LaptopSerializer(laptops_list, many=True)
        return Response(
            {
                'count': laptops_list.count(),
                'results': serializer.data
            },
            status=status.HTTP_200_OK
        )
            
    def post(self, request):
        data = request.data
        serializer = LaptopSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(
                {'message': 'Laptop created!'},
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(
                {"errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        
        
    