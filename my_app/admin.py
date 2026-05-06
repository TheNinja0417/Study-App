from django.contrib import admin
from .models import Subject, Topic, Notes, NoteType, Comment, SavedNote, NoteLike

admin.site.register(Subject)
admin.site.register(Topic)
admin.site.register(Notes)
admin.site.register(NoteType)
admin.site.register(Comment)
admin.site.register(SavedNote)
admin.site.register(NoteLike)