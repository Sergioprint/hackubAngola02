from django import forms

class indexForm(forms.Form):
    comentario=forms.CharField(widget=forms.Textarea)
    botao_ok=forms.TelInput()