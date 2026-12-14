from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

# Create your models here.
class Alumno(models.Model):
    rut = models.CharField(max_length=12, unique=True, null=False, blank=False)
    nombre = models.CharField(max_length=100, null=False, blank=False)
    apellidos = models.CharField(max_length=100, null=False, blank=False)
    email = models.EmailField(max_length=100, null=False, blank=False)
    carrera = models.CharField(max_length=100, null=False, blank=False)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name_plural = 'Alumnos'
        ordering = ['nombre',]

class Asignatura_semestre(models.Model):
    codigo = models.CharField(max_length=10, null=False, blank=False)
    nombre = models.CharField(max_length=100, null=False, blank=False)
    semestre = models.CharField(max_length=6, null=False, blank=False)
    nota_final = models.DecimalField(max_digits=2,decimal_places=1,validators=[MinValueValidator(Decimal('4.0')),MaxValueValidator(Decimal('7.0')),],)
    alumno = models.ForeignKey(Alumno,on_delete=models.CASCADE,related_name='asignaturas',)


    class Meta:
        verbose_name_plural = 'Asignaturas'
        constraints = [
            models.UniqueConstraint(
                fields=['alumno', 'codigo'],
                name='uq_alumno_codigo',
            )
        ]

    def __str__(self):
        return f'{self.codigo} - {self.nombre}'