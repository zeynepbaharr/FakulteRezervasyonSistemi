from django import forms


class OfficeBlockForm(forms.Form):
    day = forms.DateField(label="Tarih", widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}))
    start = forms.TimeField(label="Başlangıç", widget=forms.TimeInput(format="%H:%M", attrs={"type": "time"}))
    end = forms.TimeField(label="Bitiş", widget=forms.TimeInput(format="%H:%M", attrs={"type": "time"}))


class AppointmentForm(forms.Form):
    topic = forms.CharField(label="Görüşme konusu", min_length=10, max_length=200, widget=forms.Textarea(attrs={"rows": 3}))
