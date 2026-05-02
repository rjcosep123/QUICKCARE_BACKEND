from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response

from .models import Patient, VitalSign, Device
from .serializers import PatientSerializer, VitalSignSerializer, DeviceSerializer


# --- REGISTER ENDPOINT ---
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    username = request.data.get('username')
    email = request.data.get('email')
    password = request.data.get('password')
    first_name = request.data.get('first_name', '')

    if not username or not password:
        return Response(
            {'detail': 'Username and password are required.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if User.objects.filter(username=username).exists():
        return Response(
            {'username': ['This username already exists.']},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = User.objects.create_user(
        username=username,
        email=email,
        password=password,
        first_name=first_name
    )

    return Response(
        {
            'message': 'User registered successfully.',
            'username': user.username,
            'email': user.email
        },
        status=status.HTTP_201_CREATED
    )


# --- PATIENT ENDPOINTS ---
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def patient_list(request):
    if request.method == 'GET':
        patients = Patient.objects.all().order_by('-registered_at')
        serializer = PatientSerializer(patients, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# --- VITAL SIGNS ENDPOINTS ---
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def vital_list(request):
    if request.method == 'GET':
        vitals = VitalSign.objects.all().order_by('-recorded_at')
        serializer = VitalSignSerializer(vitals, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = VitalSignSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# --- DEVICE ENDPOINTS ---
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def device_list(request):
    if request.method == 'GET':
        devices = Device.objects.all()
        serializer = DeviceSerializer(devices, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = DeviceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)