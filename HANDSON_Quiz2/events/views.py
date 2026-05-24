from django.shortcuts import redirect, render

from .forms import EventRegistrationForm


def register_event(request):
    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('registration_success')
    else:
        form = EventRegistrationForm()

    return render(request, 'events/register.html', {'form': form})


def registration_success(request):
    return render(request, 'events/success.html')
