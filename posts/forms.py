from django import forms
from .models import Post


class PostForm(forms.ModelForm):

    class Meta:
        model = Post
        fields = [
            "titulo",
            "descricao",
            "imagem",
            "categoria",
            "source",
            "original_link",
        ]

        widgets = {
            "titulo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Título da publicação"
            }),

            "descricao": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Descreva a oportunidade...",
                "rows": 6
            }),

            "categoria": forms.Select(attrs={
                "class": "form-control"
            }),

            "source": forms.Select(attrs={
                "class": "form-control"
            }),

            "original_link": forms.URLInput(attrs={
                "class": "form-control",
                "placeholder": "https://..."
            }),

            "imagem": forms.ClearableFileInput(attrs={
                "class": "form-control"
            }),
        }


class indexForm(forms.Form):
    comentario=forms.CharField(widget=forms.Textarea)
    botao_ok=forms.TelInput()

