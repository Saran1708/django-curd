from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ProductSerializer
from .models import Product
from rest_framework import status
from django.db.models import Avg, Sum, F, Q


@api_view(['GET','POST'])
def all_detail(request):
    if request.method == 'POST':
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'GET':

        query =  request.GET.get("search")

        if query:
            data = Product.objects.filter(name__contains = query)
        else:
            data = Product.objects.all()

        serializer = ProductSerializer(data,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
       
@api_view(['GET','PUT','DELETE','PATCH'])
def get_detail(request,pk):

        try:
            data =  Product.objects.get(pk=pk)
        except data.DoesNotExist:
            return Response({"message":"Product Does not Exist"}, status=status.HTTP_404_NOT_FOUND)
        

        if request.method == 'GET':
            serializer = ProductSerializer(data)
            return Response(serializer.data,status=status.HTTP_200_OK)
        
        if request.method == 'PUT':
            serializer = ProductSerializer(data,data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_200_OK)
            else:
                return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
        if request.method == 'PATCH':
            serializer = ProductSerializer(data,data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_200_OK)
            else:
                return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
            
        if request.method == 'DELETE':
            data.delete()
            return Response({"message":"Deleted Succesfully"},status=status.HTTP_200_OK)
        

# ORM 

@api_view(['GET'])
def demo_orm(request):


    data = Product.objects.all()

    search  = request.GET.get("search")
    if search:
        serializer = data.filter(name__contains=search)

    remove = request.GET.get("exclude")
    if remove:
        serializer = remove.exclude(name__contains=remove)

    order = request.GET.get("order")
    if order:
        serializer= data.order_by(order)

    present = request.GET.get("id")
    if data.filter(present=present).exists():
        return Response({"Message":"Product exists"}, status=status.HTTP_200_OK)
    
    if request.GET.get("count"):
        return Response({"COUNT":data.count()},status=status.HTTP_200_OK)
    
    starts = request.GET.get("starts")
    if starts:
        products = products.filter(name__istartswith=starts)

    ends = request.GET.get("ends")
    if ends:
        products = products.filter(name__iendswith=ends)

    min_price = request.GET.get("min")
    max_price = request.GET.get("max")
    if min_price and max_price:
        products = products.filter(price__range=(min_price, max_price))


    avg = request.GET.get("avg")
    if avg:
        total = data.aggregate(avg=Avg(avg))
        return total
    
    sum = request.GET.get("Sum")
    if sum:
        new = data.aggregate(sum=Sum(sum))
        return new
    
    if request.GET.get("increase"):
        amount = request.GET.get("amount")
        data.update(price = F("price") + amount)
        return Response("updated")
    
    if request.GET.get("q_op"):
        products= data.filter(
            Q(name__icontains='gaming laptop') | Q(price__gt = 500)
        )

    serializer = ProductSerializer(products,many=True)
    return Response(serializer.data)
