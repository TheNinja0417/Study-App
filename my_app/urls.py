from django.urls import path
from . import views

app_name = "my_app"

urlpatterns = [
   path("", views.home, name="home"),
   path("upload/", views.upload_note, name="upload_note"),
   path("comment/<int:note_id>/", views.add_comment, name="add_comment"),
]
