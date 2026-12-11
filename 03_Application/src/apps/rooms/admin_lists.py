"""Shared GET controls; Django ChangeList still applies lookups, search and pagination."""
from django import forms
from .models import Faculty


class ListControlsMixin:
    control_filters = ()
    search_hint = 'Ara'

    def changelist_view(self, request, extra_context=None):
        if not self.has_view_or_change_permission(request):
            return super().changelist_view(request, extra_context)
        fields = {'q': forms.CharField(label=self.search_hint, required=False)} if self.search_fields else {}
        for name, label, choices in self.control_filters:
            if choices == 'faculties':
                choices = [(str(pk), title) for pk, title in Faculty.objects.order_by('name').values_list('pk', 'name')]
            fields[name] = forms.DateField(label=label, required=False, widget=forms.DateInput(attrs={'type': 'date'})) if choices == 'date' else forms.ChoiceField(label=label, required=False, choices=[('', 'Tümü'), *choices])
        form_type = type('ListControls', (forms.Form,), dict(fields))
        form = form_type(request.GET if request.GET else None)
        # Empty filters must not become database lookups; invalid dates/choices show errors.
        query = request.GET.copy()
        if form.is_bound:
            form.is_valid()
            for name in fields:
                if not query.get(name) or name in form.errors:
                    query.pop(name, None)
        original = request.GET
        request.GET = query
        try:
            return super().changelist_view(request, {**(extra_context or {}), 'list_controls': form})
        finally:
            request.GET = original
