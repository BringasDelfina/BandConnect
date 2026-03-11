from django import forms
from .models import Banda, Evento, Comentario, Entrada, Valoracion

class BandaForm(forms.ModelForm):
    class Meta:
        model = Banda
        fields = ['genero','nombre','integrantes','imagen']
        widgets = {
            'genero': forms.Select(attrs={'class' : 'form-control custom-class'}),
            'nombre' : forms.TextInput(attrs={'class' : 'form-control custom-class'}),
            'integrantes': forms.TextInput(attrs={'class' : 'forms-control custom-class'}),
            'imagen' : forms.ClearableFileInput(attrs={'class' : 'form-control-file'})
        }

class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ['banda','fecha','lugar','ciudad','entradas']
        widgets = {
            'banda': forms.Select(attrs={'class' : 'form-control custom-class'}),
            'fecha' : forms.DateInput(attrs={'class' : 'form-control custom-class', 'type': 'date'}),
            'lugar': forms.TextInput(attrs={'class' : 'forms-control custom-class'}),
            'ciudad' : forms.TextInput(attrs={'class' : 'form-control custom-class'}),
            'entradas' : forms.NumberInput(attrs={'class' : 'form-control custom-class'})
                    }
        
class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['evento','autor','texto']
        widgets = {
            'evento': forms.Select(attrs={'class' : 'form-control custom-class'}),
            'autor' : forms.Select(attrs={'class' : 'form-control custom-class'}),
            'texto': forms.Textarea(attrs={'class' : 'forms-control custom-class', 'rows':4, 'cols':15})
        }

class EntradaCompraForm(forms.ModelForm):
    class Meta:
        model = Entrada
        fields = ['cantidad']
        widgets = {
            'cantidad': forms.NumberInput(attrs={'class' : 'form-control custom-class', 'min': 1})
        }

class ValoracionForm(forms.ModelForm):
    class Meta:
        model = Valoracion
        fields = ['puntuacion','comentario']
        widgets = {
            'puntuacion': forms.NumberInput(attrs={'class' : 'forms-control custom-class', 'min': 1, 'max': 5}),
            'comentario' : forms.Textarea(attrs={'class' : 'form-control custom-class', 'rows':4, 'cols':15})
        }