from django.db import models

class Leitura(models.Model):
    '''Armazena leituras de temperatura e umidade.'''
    temperatura = models.FloatField()
    '''Campo float para valores decimais (temperatura)'''
    umidade = models.FloatField()
    '''Campo float para valores decimais (umidade)'''
    data_hora = models.DateTimeField(auto_now_add=True)
    '''Data e hora do registro, preenchido automaticamente na criação'''

    def __str__(self):
        return f"{self.temperatura}°C, {self.umidade}% em {self.data_hora}"


class Alerta(models.Model):
    '''Armazena alertas de valores críticos'''
    TIPOS = [
        ('TEMP_ALTA', 'Temperatura Alta'),
        ('TEMP_BAIXA', 'Temperatura Baixa'),
        ('UMIDADE_BAIXA', 'Umidade Baixa'),
    ]
    
    tipo = models.CharField(max_length=20, choices=TIPOS)
    mensagem = models.TextField()
    data_hora = models.DateTimeField(auto_now_add=True)
    lido = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-data_hora']
        
    def __str__(self):
        return f'{self.get_tipo_display()} - {self.data_hora}'