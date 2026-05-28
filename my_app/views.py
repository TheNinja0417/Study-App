from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Notes, Subject, Topic, NoteType
from .forms import NoteUploadForm


@login_required(login_url='users:login')
def home(request):
    notes = Notes.objects.select_related("user", "topic", "note_type").order_by("-upload_date")
    subjects = Subject.objects.all().order_by("year", "subject_name")
    topics = Topic.objects.select_related("subject").all()
    note_types = NoteType.objects.all()

    context = {
        "notes": notes,
        "subjects": subjects,
        "topics": topics,
        "note_types": note_types,
    }

    return render(request, "my_app/home.html", context)


@login_required(login_url='users:login')
def upload_note(request):
    if request.method == "POST":
        form = NoteUploadForm(request.POST, request.FILES)

        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()

            messages.success(request, "Note uploaded successfully.")
            return redirect("my_app:home")
    else:
        form = NoteUploadForm()

    return render(request, "my_app/upload_note.html", {"form": form})