from django import forms
from .models import PartnerLead

class PartnerLeadForm(forms.ModelForm):
    class Meta:
        model = PartnerLead
        fields = ["name", "phone", "email", "city", "pincode"]

    # Add placeholders for UI consistency
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].widget.attrs.update({'placeholder': 'Your Name', 'class': 'form-control rounded-pill'})
        self.fields['phone'].widget.attrs.update({'placeholder': 'Phone Number', 'class': 'form-control rounded-pill'})
        self.fields['email'].widget.attrs.update({'placeholder': 'E-Mail Id', 'class': 'form-control rounded-pill'})
        self.fields['city'].widget.attrs.update({'class': 'form-select rounded-pill'})
        self.fields['pincode'].widget.attrs.update({'placeholder': 'Pin Code', 'class': 'form-control rounded-pill'})
