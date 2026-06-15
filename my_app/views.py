from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Notes, Subject, Topic, NoteType, Comment
from .forms import NoteUploadForm


@login_required(login_url='users:login')
def home(request):
    notes = Notes.objects.select_related("user", "topic", "note_type")

    sort = request.GET.get("sort")

    if sort == "oldest":
        notes = notes.order_by("upload_date")
    elif sort == "title":
        notes = notes.order_by("title")
    else:
        notes = notes.order_by("-upload_date")

    subjects = Subject.objects.all().order_by("year", "subject_name")
    topics = Topic.objects.select_related("subject").all()
    note_types = NoteType.objects.all()

    context = {
        "notes": notes,
        "subjects": subjects,
        "topics": topics,
        "note_types": note_types,
        "sort": sort,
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

@login_required(login_url='users:login')
def add_comment(request, note_id):
    note = Notes.objects.get(id=note_id)

    if request.method == "POST":
        comment_text = request.POST.get("comment_text")

        if comment_text:
            Comment.objects.create(
                comment_text=comment_text,
                user=request.user,
                notes=note
            )

    return redirect("my_app:home")