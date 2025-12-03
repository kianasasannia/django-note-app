from django.shortcuts import render,redirect
from .models import Note
from .forms import NoteForm

def home (request):
    notes=Note.objects.all().order_by("-created_at")
    form=NoteForm()
    if request.method=='POST':
        form=NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/")
    return render(request,"home.html",{"form":form,"notes":notes})


def delete_note(request,id):
    note=Note.objects.get(id=id)
    note.delete()
    return redirect("/")

