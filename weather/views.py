from django.contrib.auth.models import User
from django.contrib.auth import authenticate, logout
from django.contrib.auth import login as django_login
import requests
from .models import WeatherRecord
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.response import Response
from .serializers import WeatherSeralizer, UserRegisterSerializer
from rest_framework.views import APIView
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView

# @api_view(['POST','GET'])
# @permission_classes([IsAuthenticated])
class WeatherAPI(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        city = request.data.get('location')
    
        if not city:
            return Response({"error": "Location parameter is required."})
        
        # 1. Fetch raw data from WeatherAPI
        api_url = f'http://api.weatherapi.com/v1/current.json?key=17c7a929935c4e658f962806261206&q={city}&aqi=no'
        api_response = requests.get(api_url)
        
        if api_response.status_code != 200:
            return Response({"error": f"Could not fetch weather data for '{city}'."})
            
        weather_data = api_response.json()
        
        # 2. Extract and flatten the keys manually
        flat_data = {
            'location_name': weather_data.get('location', {}).get('name'),
            'last_updated': weather_data.get('current', {}).get('last_updated'),
            'temperature_c': weather_data.get('current', {}).get('temp_c'),
            'condition_text': weather_data.get('current', {}).get('condition', {}).get('text'),
            'humidity': weather_data.get('current', {}).get('humidity'),
            'wind_kph': weather_data.get('current', {}).get('wind_kph'),
            'feelslike_c': weather_data.get('current', {}).get('feelslike_c'),
            'chance_of_rain': weather_data.get('current', {}).get('chance_of_rain', 0),
        }
        
        # 3. Pass the flat dictionary straight to the serializer
        serializer = WeatherSeralizer(data=flat_data)
        
        # 4. Validate and save
        if serializer.is_valid():
            serializer.save()
            
            return Response({
                "message": f"Weather data for {city} successfully saved.",
                "data": weather_data
            })
            
        return Response(serializer.errors)
    def get(self,req):
        return Response({"message":"Use post method to make a weather api call"})


class Home(APIView):
    permission_classes = [AllowAny]
    def get(self,request):
        return Response({
        "message": "Welcome!",
    })



class Login(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        username = request.data.get('username')
        password = request.data.get('password')
        
        if not username or not password:
            return Response(
                {"error": "Both username and password are required."}
            )
            
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Establishes the session for session-based auth
            django_login(request, user) 
            return Response({
                "message": "Login successful.",
                "username": user.username
            })
            
        return Response(
            {"error": "Invalid username or password."}
        )

    

class Register(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        # 1. Feed the incoming request data into the serializer
        serializer = UserRegisterSerializer(data=request.data)
        
        # 2. Check validations (missing fields, duplicate usernames, email formats, etc.)
        if serializer.is_valid():
            # 3. Executes the custom create method we defined above
            serializer.save()
            return Response({
                "message": "User registered successfully."
            })
            
        # If validation fails, DRF automatically bundles up clean error messages
        return Response(serializer.errors)


class Logout(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,req):
        logout(req)
        return Response({
                "message": "User Logged Out successfully."
            })
    

class WeatherRecordListAPIView(ListCreateAPIView):
    queryset = WeatherRecord.objects.all()
    serializer_class = WeatherSeralizer
    permission_classes = [AllowAny]

class WeatherRecordDetailAPIView(
    RetrieveUpdateDestroyAPIView
):
    queryset = WeatherRecord.objects.all()
    serializer_class = WeatherSeralizer
    permission_classes = [AllowAny]