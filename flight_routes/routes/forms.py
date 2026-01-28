from django import forms
from .models import AirportRoute

class AirportRouteForm(forms.ModelForm):
    class Meta:
        model = AirportRoute
        fields = ['airport_code', 'position', 'duration']

class NthNodeForm(forms.Form):
    airport_code = forms.CharField(max_length=10)
    position = forms.ChoiceField(choices=[('LEFT','Left'),('RIGHT','Right')])
    n = forms.IntegerField(min_value=1)

class BetweenAirportForm(forms.Form):
    source = forms.CharField(max_length=10)
    destination = forms.CharField(max_length=10)
