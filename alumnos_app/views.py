from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.throttling import AnonRateThrottle

from .models import Alumno, AsignaturaSemestre
from .serializers import AlumnoSerializer, AsignaturaSemestreSerializer

# Create your views here.
@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def crear_alumno(request):
    serializado = AlumnoSerializer(data=request.data)

    if serializado.is_valid():
        serializado.save()
        return Response(serializado.data, status=status.HTTP_201_CREATED)

    return Response(serializado.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_alumnos(request):
    serializador = AlumnoSerializer(Alumno.objects.all(), many=True)

    return Response(serializador.data, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def asignaturas_de_alumno(request,id):
    try:
        alumno = Alumno.objects.get(id=id)
        asignaturas = alumno.asignaturas.all()
        serializer = AsignaturaSemestreSerializer(asignaturas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Alumno.DoesNotExist:
                    return Response({'error': 'Alumno no existe'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def  modificar_alumno(request,id):
    try:
        alumno = Alumno.objects.get(id=id)
        serializado = AlumnoSerializer(alumno, data=request.data, partial=True)
        if serializado.is_valid():
            serializado.save()
            return Response(serializado.data, status=status.HTTP_200_OK)
        return Response(serializado.errors, status=status.HTTP_400_BAD_REQUEST)

    except Alumno.DoesNotExist:
        return Response({'error': 'Alumno no existe'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_alumno(request,id):
    try:
        alumno = Alumno.objects.get(id=id)
        alumno.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except Alumno.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)



@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def crear_asignatura(request):
    serializado = AsignaturaSemestreSerializer(data=request.data)
    if serializado.is_valid():
        serializado.save()
        return Response(serializado.data, status=status.HTTP_201_CREATED)
    return Response(serializado.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_asignaturas(request):
    asignaturas = AsignaturaSemestre.objects.all()
    serializado = AsignaturaSemestreSerializer(asignaturas, many=True)
    return Response(serializado.data, status=status.HTTP_200_OK)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_asignatura(request, id):
    try:
        asignatura = AsignaturaSemestre.objects.get(id=id)
        serializado = AsignaturaSemestreSerializer(asignatura, data=request.data, partial=True)
        if serializado.is_valid():
            serializado.save()
            return Response(serializado.data, status=status.HTTP_200_OK)
        return Response(serializado.errors, status=status.HTTP_400_BAD_REQUEST)
    except AsignaturaSemestre.DoesNotExist:
        return Response({'error': 'Asignatura no existe'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_asignatura(request, id):
    try:
        asignatura = AsignaturaSemestre.objects.get(id=id)
        asignatura.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except AsignaturaSemestre.DoesNotExist:
        return Response({'error': 'Asignatura no existe'}, status=status.HTTP_404_NOT_FOUND)














class LoginThrottle(AnonRateThrottle):
    rate = '5/min'
@api_view(['POST'])
@permission_classes([AllowAny])
@throttle_classes([LoginThrottle])
def login(request):
    usuario = request.data.get('username')
    password = request.data.get('password')

    if not usuario or not password:
        return Response(
            {'error': 'Se requieren usuario y contraseña'},
            status=status.HTTP_400_BAD_REQUEST
        )
    user = authenticate(request, username=usuario, password=password)

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'usuario': user.username,
            'user_id': user.id,
        },status=status.HTTP_200_OK)
    else:
        return Response(
            {'error': 'Credenciales no validas'},
            status=status.HTTP_401_UNAUTHORIZED
        )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    request.user.auth_token.delete()
    return Response({
        "message": "Usario ha cerrado sesión correctamente"
    },status=status.HTTP_202_ACCEPTED)