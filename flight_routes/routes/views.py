from django.shortcuts import render
from .models import AirportRoute
from .forms import AirportRouteForm, NthNodeForm, BetweenAirportForm

def add_route(request):
    form = AirportRouteForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        form = AirportRouteForm()  # reset form after save

    return render(
        request,
        'routes/add_route.html',
        {'form': form}
    )



def nth_node(request):
    result = None
    form = NthNodeForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        airport_code = form.cleaned_data['airport_code']
        position = form.cleaned_data['position']
        n = form.cleaned_data['n']

        routes = AirportRoute.objects.filter(
            airport_code=airport_code,
            position=position
        ).order_by('id')

        if routes.count() >= n:
            result = routes[n - 1]

    return render(
        request,
        'routes/nth_node.html',
        {
            'form': form,
            'result': result
        }
    )


def longest_node(request):
    route = AirportRoute.objects.order_by('-duration').first()

    return render(
        request,
        'routes/longest.html',
        {'route': route}
    )



def shortest_between(request):
    result = None
    form = BetweenAirportForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        source = form.cleaned_data['source']
        destination = form.cleaned_data['destination']

        result = AirportRoute.objects.filter(
            airport_code__in=[source, destination]
        ).order_by('duration').first()

    return render(
        request,
        'routes/shortest.html',
        {
            'form': form,
            'result': result
        }
    )

