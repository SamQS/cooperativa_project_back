from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from .models import AdminUser, EFAuditado, EFTrimestrales, EFClasiRiesgos, EFMemoriaAnual, RequisitoPlazoFijo, RequisitoMovible, GuiaFinanzas, NuestrasVoces, CarruselHome
from .serializers import EFAuditadoSerializer, EFTrimestralesSerializer, EFClasiRiesgosSerializer, EFMemoriaAnualSerializer, RequisitoPlazoFijoSerializer, RequisitoMovibleSerializer, GuiaFinanzasSerializer, NuestrasVocesSerializer, CarruselHomeSerializer
from django.core.mail import send_mail, BadHeaderError
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


@api_view(['POST'])
def login_admin(request):
    email = request.data.get('email')
    password = request.data.get('password')

    try:
        admin = AdminUser.objects.get(email=email) # pylint: disable=no-member
        if admin.password == password:
            return Response({"success": True})
        else:
            return Response({"success": False, "error": "Contraseña incorrecta"})
    except AdminUser.DoesNotExist: # pylint: disable=no-member
        return Response({"success": False, "error": "Usuario no encontrado"})

# EEFF Auditados
# === LISTAR (CLIENTE) ===
@api_view(['GET'])
@permission_classes([AllowAny])
def listar_efauditados(request):
    queryset = EFAuditado.objects.all().order_by('-fecha_subida') # pylint: disable=no-member
    serializer = EFAuditadoSerializer(queryset, many=True)
    return Response(serializer.data)


# === CREAR (ADMIN) ===
@api_view(['POST'])
def crear_efauditado(request):
    serializer = EFAuditadoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# === ELIMINAR (ADMIN) ===
@api_view(['DELETE'])
def eliminar_efauditado(request, pk):
    try:
        ef = EFAuditado.objects.get(pk=pk) # pylint: disable=no-member
    except EFAuditado.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)
    ef.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# === EDITAR (ADMIN) ===
@api_view(['PUT'])
def editar_efauditado(request, pk):
    try:
        ef = EFAuditado.objects.get(pk=pk)  # pylint: disable=no-member
    except EFAuditado.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)

    serializer = EFAuditadoSerializer(ef, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# EEFF Trimestrales
# === LISTAR (CLIENTE) ===
@api_view(['GET'])
@permission_classes([AllowAny])
def listar_eftrimestrales(request):
    queryset = EFTrimestrales.objects.all().order_by('-fecha_subida') # pylint: disable=no-member
    serializer = EFTrimestralesSerializer(queryset, many=True)
    return Response(serializer.data)

# === CREAR (ADMIN) ===
@api_view(['POST'])
def crear_eftrimestrales(request):
    serializer = EFTrimestralesSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# === ELIMINAR (ADMIN) ===
@api_view(['DELETE'])
def eliminar_eftrimestrales(request, pk):
    try:
        ef = EFTrimestrales.objects.get(pk=pk) # pylint: disable=no-member
    except EFTrimestrales.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)
    ef.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# === EDITAR (ADMIN) ===
@api_view(['PUT'])
def editar_eftrimestrales(request, pk):
    try:
        ef = EFTrimestrales.objects.get(pk=pk)  # pylint: disable=no-member
    except EFTrimestrales.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)

    serializer = EFTrimestralesSerializer(ef, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# Clasificacion de Riesgos
# === LISTAR (CLIENTE) ===
@api_view(['GET'])
@permission_classes([AllowAny])
def listar_efclasiRiesgos(request):
    queryset = EFClasiRiesgos.objects.all().order_by('-fecha_subida') # pylint: disable=no-member
    serializer = EFClasiRiesgosSerializer(queryset, many=True)
    return Response(serializer.data)

# === CREAR (ADMIN) ===
@api_view(['POST'])
def crear_efclasiRiesgos(request):
    serializer = EFClasiRiesgosSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# === ELIMINAR (ADMIN) ===
@api_view(['DELETE'])
def eliminar_efclasiRiesgos(request, pk):
    try:
        ef = EFClasiRiesgos.objects.get(pk=pk) # pylint: disable=no-member
    except EFClasiRiesgos.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)
    ef.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# === EDITAR (ADMIN) ===
@api_view(['PUT'])
def editar_efclasiRiesgos(request, pk):
    try:
        ef = EFClasiRiesgos.objects.get(pk=pk)  # pylint: disable=no-member
    except EFClasiRiesgos.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)

    serializer = EFClasiRiesgosSerializer(ef, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Memoria anual
# === LISTAR (CLIENTE) ===
@api_view(['GET'])
@permission_classes([AllowAny])
def listar_efmemoriaAnual(request):
    queryset = EFMemoriaAnual.objects.all().order_by('-fecha_subida') # pylint: disable=no-member
    serializer = EFMemoriaAnualSerializer(queryset, many=True)
    return Response(serializer.data)

# === CREAR (ADMIN) ===
@api_view(['POST'])
def crear_efmemoriaAnual(request):
    serializer = EFMemoriaAnualSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# === ELIMINAR (ADMIN) ===
@api_view(['DELETE'])
def eliminar_efmemoriaAnual(request, pk):
    try:
        ef = EFMemoriaAnual.objects.get(pk=pk) # pylint: disable=no-member
    except EFMemoriaAnual.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)
    ef.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# === EDITAR (ADMIN) ===
@api_view(['PUT'])
def editar_efmemoriaAnual(request, pk):
    try:
        ef = EFMemoriaAnual.objects.get(pk=pk)  # pylint: disable=no-member
    except EFMemoriaAnual.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)

    serializer = EFMemoriaAnualSerializer(ef, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Requisitos Plazo Fijo
@api_view(["GET"])
def listar_requisitos(request):
    requisitos = RequisitoPlazoFijo.objects.all() # pylint: disable=no-member
    serializer = RequisitoPlazoFijoSerializer(requisitos, many=True)
    return Response(serializer.data)

@api_view(["POST"])
def crear_requisito(request):
    serializer = RequisitoPlazoFijoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@api_view(["DELETE"])
def eliminar_requisito(request, id):
    requisito = RequisitoPlazoFijo.objects.get(id=id) # pylint: disable=no-member
    requisito.delete()
    return Response(status=204)


# Requisitos Plazo Movil
@api_view(["GET"])
def listar_requisitosMovil(request):
    requisitos = RequisitoMovible.objects.all() # pylint: disable=no-member
    serializer = RequisitoMovibleSerializer(requisitos, many=True)
    return Response(serializer.data)

@api_view(["POST"])
def crear_requisitoMovil(request):
    serializer = RequisitoMovibleSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@api_view(["DELETE"])
def eliminar_requisitoMovil(request, id):
    requisito = RequisitoMovible.objects.get(id=id) # pylint: disable=no-member
    requisito.delete()
    return Response(status=204)

@api_view(['PUT'])
def editar_guiasFinanzas(request, pk):
    try:
        guia = GuiaFinanzas.objects.get(id=pk)  # pylint: disable=no-member
    except GuiaFinanzas.DoesNotExist:  # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)

    serializer = GuiaFinanzasSerializer(guia, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



#Guia de Finanzas
@api_view(['GET'])
def lista_guiasFinanzas(request):
    guias = GuiaFinanzas.objects.all().order_by('-id') # pylint: disable=no-member
    serializer = GuiaFinanzasSerializer(guias, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def crear_guiasFinanzas(request):
    serializer = GuiaFinanzasSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def eliminar_guiasFinanzas(request, pk):
    try:
        guia = GuiaFinanzas.objects.get(id=pk) # pylint: disable=no-member
        guia.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except GuiaFinanzas.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)


    

#Nuestras Voces
@api_view(['GET'])
def lista_nuestrasVoces(request):
    guias = NuestrasVoces.objects.all().order_by('-id') # pylint: disable=no-member
    serializer = NuestrasVocesSerializer(guias, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def crear_nuestrasVoces(request):
    serializer = NuestrasVocesSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def eliminar_nuestrasVoces(request, pk):
    try:
        guia = NuestrasVoces.objects.get(id=pk) # pylint: disable=no-member
        guia.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except NuestrasVoces.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)


#Carrusel Home
@api_view(['GET'])
def lista_carruselHome(request):
    items = CarruselHome.objects.all().order_by('-id') # pylint: disable=no-member
    serializer = CarruselHomeSerializer(items, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def crear_carruselHome(request):
    serializer = CarruselHomeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def eliminar_carruselHome(request, pk):
    try:
        item = CarruselHome.objects.get(id=pk) # pylint: disable=no-member
        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except CarruselHome.DoesNotExist: # pylint: disable=no-member
        return Response({'error': 'No encontrado'}, status=status.HTTP_404_NOT_FOUND)