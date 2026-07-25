from rest_framework.views import APIView, Response, status
from .models import Book
from .serializers import BookSerializer


class BookAPIView(APIView):
    def get(self, request):
        book_list = Book.objects.order_by('price')
        
        if not book_list.exists():
            return Response(
                {'message': 'No data found!'},
                status=status.HTTP_200_OK
            )
            
            
        serializer = BookSerializer(book_list,many=True)
        return Response(
            {
            'count': book_list.count(),
            'results': serializer.data
            },
            
            status=status.HTTP_200_OK
        )
    
    
    def post(self, request):
        data = request.data
        serializer = BookSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {'message': 'Book created!'},
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(
                {"errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST
            )
        