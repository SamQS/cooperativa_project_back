from rest_framework import serializers
from .models import EFAuditado, EFTrimestrales, EFClasiRiesgos, EFMemoriaAnual, RequisitoPlazoFijo, RequisitoMovible, GuiaFinanzas, NuestrasVoces, CarruselHome

class EFAuditadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = EFAuditado
        fields = '__all__'

class EFTrimestralesSerializer(serializers.ModelSerializer):
    class Meta:
        model = EFTrimestrales
        fields = '__all__'

class EFClasiRiesgosSerializer(serializers.ModelSerializer):
    class Meta:
        model = EFClasiRiesgos
        fields = '__all__'

class EFMemoriaAnualSerializer(serializers.ModelSerializer):
    class Meta:
        model = EFMemoriaAnual
        fields = '__all__'

class RequisitoPlazoFijoSerializer(serializers.ModelSerializer):
    class Meta:
        model = RequisitoPlazoFijo
        fields = "__all__"

class RequisitoMovibleSerializer(serializers.ModelSerializer):
    class Meta:
        model = RequisitoMovible
        fields = "__all__"


class GuiaFinanzasSerializer(serializers.ModelSerializer):
    class Meta:
        model = GuiaFinanzas
        fields = '__all__'

class NuestrasVocesSerializer(serializers.ModelSerializer):
    class Meta:
        model = NuestrasVoces
        fields = '__all__'

class CarruselHomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarruselHome
        fields = '__all__'