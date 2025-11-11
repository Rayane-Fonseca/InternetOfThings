from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Leitura, Alerta
from .serializers import LeituraSerializer, AlertaSerializer
from django.utils import timezone
from datetime import timedelta

class LeituraViewSet(viewsets.ModelViewSet):
    queryset = Leitura.objects.all()
    serializer_class = LeituraSerializer

    @action(detail=False, methods=['get'])
    def ultima(self, request):
        """Retorna a última leitura"""
        leitura = Leitura.objects.order_by('-data_hora').first()  # mais recente
        if leitura:
            serializer = self.get_serializer(leitura)
            return Response(serializer.data)
        return Response({'erro': 'Nenhuma leitura foi encontrada'})

    @action(detail=False, methods=['get'])
    def ultimas_24h(self, request):
        """Retorna leituras das últimas 24 horas"""
        agora = timezone.now()
        ha_24h = agora - timedelta(hours=24)
        leituras = Leitura.objects.filter(data_hora__gte=ha_24h)
        serializer = self.get_serializer(leituras, many=True)
        return Response(serializer.data)

class AlertaViewSet(viewsets.ModelViewSet):
    queryset = Alerta.objects.all()
    serializer_class = AlertaSerializer

    @action(detail=False, methods=['get'])
    def nao_lido(self, request):
        """Retorna alertas não lidos"""
        alertas = Alerta.objects.filter(lido=False)
        serializer = self.get_serializer(alertas, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def marcar_lido(self, request, pk=None):
        """Marcar alerta como lido"""
        alerta = self.get_object()
        alerta.lido = True
        alerta.save()
        serializer = self.get_serializer(alerta)
        return Response(serializer.data)