from django import forms
from .models import Notes

class NoteUploadForm(forms.ModelForm):
    class Meta:
        model = Notes
        fields = ["title", "description", "file", "topic", "note_type"]