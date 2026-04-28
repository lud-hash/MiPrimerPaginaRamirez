from django import forms
class AutorForm(forms.Form):
    nombre, apellido, email = forms.CharField(), forms.CharField(), forms.EmailField()
class CategoriaForm(forms.Form):
    nombre = forms.CharField()
class PostForm(forms.Form):
    titulo, contenido, fecha = forms.CharField(), forms.CharField(widget=forms.Textarea), forms.DateField(widget=forms.SelectDateWidget)