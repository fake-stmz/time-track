from django.shortcuts import render
from .models import TimeEntries

# Create your views here.
def task_list(request):

    tasks = TimeEntries.objects.all()

    duration_filter = request.GET.get("duration", "")
    if duration_filter:
        tasks = tasks.filter(duration__lte = duration_filter)

    time_sum = 0
    for task in tasks:
        time_sum += task.duration

    context = {
        'tasks': tasks,
        'time_sum': time_sum,
        'duration_filter': duration_filter
    }

    return render(request, 'list.html', context)


def add_task(request):

    if request.method == "POST":
        description = request.POST.get("description")
        duration = request.POST.get("duration")

        TimeEntries.objects.create(description=description, duration=duration)

    return render(request, 'add_task.html')