from django import forms
from .models import Note

class NoteForm (forms.ModelForm):
    class Meta:
        model=Note
        fields=['text']
        widgets={
            "text":forms.TextInput(attrs={
                "class":"form-control form-control-lg",
                "placeholder":"write your note.."
            })
        }
        