from django.db import models
from django.urls import reverse_lazy

class BaseName(models.Model):
    name = models.CharField(max_length=150, verbose_name='Nombre del Paciente')
    created = models.DateTimeField(auto_now=False, auto_now_add=True)
    updated = models.DateTimeField(auto_now=True, auto_now_add=False)

    class Meta:
        abstract = True

    def __str__(self):
        return self.name

class TipoHerida(BaseName):
    descripcion = models.CharField(max_length=256, verbose_name='Descripción Clínica')

    class Meta:
        verbose_name = 'Tipo de Herida'
        verbose_name_plural = 'Tipos de Heridas'

class RegistroClinico(BaseName):
    fecha_visita = models.DateField(verbose_name='Fecha de Visita')
    tipo_herida = models.ForeignKey(TipoHerida, on_delete=models.CASCADE, verbose_name='Tipo de Herida')
    estado_tejido = models.CharField(max_length=150, verbose_name='Estado del Tejido (Ej. Granulación, Necrótico)')
    insumos = models.CharField(max_length=256, verbose_name='Insumos Utilizados')
    image = models.ImageField(upload_to='registros', verbose_name='Fotografía de la Herida')

    class Meta:
        verbose_name = 'Registro Clínico'
        verbose_name_plural = 'Registros Clínicos'

    def get_edit_url(self):
        return reverse_lazy('movies:movies-edit', kwargs={'pk': self.pk})

    def get_delete_url(self):
        return reverse_lazy('movies:movies-delete', kwargs={'pk': self.pk})

    def get_detail_url(self):
        return reverse_lazy('movies:movies-detail', kwargs={'pk': self.pk})