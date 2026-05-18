from django.shortcuts import render, redirect
from .models import Job
from .forms import ApplicationForm


def home(request):

    query = request.GET.get('q')

    if query:
        jobs = Job.objects.filter(title__icontains=query)

    else:
        jobs = Job.objects.all()

    return render(request, 'home.html', {'jobs': jobs})


def job_detail(request, id):

    job = Job.objects.get(id=id)

    return render(request, 'detail.html', {'job': job})


def apply_job(request):

    if request.method == 'POST':

        form = ApplicationForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = ApplicationForm()

    return render(request, 'apply.html', {'form': form})