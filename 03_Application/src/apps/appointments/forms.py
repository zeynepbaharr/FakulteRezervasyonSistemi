from django import forms
from django.utils import timezone


class OfficeBlockForm(forms.Form):
    day = forms.DateField(label="Tarih", widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}))
    start = forms.TimeField(label="Başlangıç", widget=forms.TimeInput(format="%H:%M", attrs={"type": "time"}))
    end = forms.TimeField(label="Bitiş", widget=forms.TimeInput(format="%H:%M", attrs={"type": "time"}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["day"].widget.attrs["min"] = timezone.localdate().isoformat()
        for name in ("start", "end"):
            self.fields[name].widget.attrs.update({"min": "08:00", "max": "18:00", "step": 60})


class AppointmentForm(forms.Form):
    topic = forms.CharField(label="Görüşme konusu", min_length=10, max_length=200,
                           widget=forms.Textarea(attrs={"rows": 4, "minlength": 10, "aria-describedby": "topic-help topic-count"}))
