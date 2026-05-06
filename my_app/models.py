from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Subject(models.Model):
    subject_name = models.CharField(max_length=100)
    year = models.IntegerField()

    def __str__(self):
        return f"Year {self.year} - {self.subject_name}"


class Topic(models.Model):
    topic_name = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    def __str__(self):
        return self.topic_name


class NoteType(models.Model):
    type_name = models.CharField(max_length=100)

    def __str__(self):
        return self.type_name


class Notes(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    file = models.FileField(upload_to='notes/')
    upload_date = models.DateTimeField(default=timezone.now)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    note_type = models.ForeignKey(NoteType, on_delete=models.CASCADE)

    def __str__(self):
        return self.title


class Comment(models.Model):
    comment_text = models.TextField()
    comment_date = models.DateTimeField(default=timezone.now)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    notes = models.ForeignKey(Notes, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} - {self.notes.title}"


class SavedNote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    notes = models.ForeignKey(Notes, on_delete=models.CASCADE)
    saved_date = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('user', 'notes')


class NoteLike(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    notes = models.ForeignKey(Notes, on_delete=models.CASCADE)
    like_date = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('user', 'notes')