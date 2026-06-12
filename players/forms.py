from django import forms
from django.utils import timezone

from .models import Player, PlayerProfile


class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = [
            "name",
            "nationality",
            "birth_date",
            "shirt_number",
            "market_value",
            "dominant_foot",
            "status",
            "is_featured",
            "photo_url",
            "club",
            "positions",
        ]
        widgets = {
            "birth_date": forms.DateInput(attrs={"type": "date"}),
            "positions": forms.CheckboxSelectMultiple(),
        }
        labels = {"photo_url": "Photo URL"}

    def clean_birth_date(self):
        birth_date = self.cleaned_data["birth_date"]
        if birth_date >= timezone.now().date():
            raise forms.ValidationError("Birth date must be in the past.")
        return birth_date

    def clean_market_value(self):
        value = self.cleaned_data["market_value"]
        if value < 0:
            raise forms.ValidationError("Market value cannot be negative.")
        return value


class PlayerProfileForm(forms.ModelForm):
    class Meta:
        model = PlayerProfile
        fields = ["height_cm", "weight_kg", "debut_date", "biography"]
        widgets = {
            "debut_date": forms.DateInput(attrs={"type": "date"}),
            "biography": forms.Textarea(attrs={"rows": 5}),
        }

    def clean_height_cm(self):
        height = self.cleaned_data["height_cm"]
        if height < 140 or height > 230:
            raise forms.ValidationError("Height should be between 140 and 230 cm.")
        return height

    def clean_weight_kg(self):
        weight = self.cleaned_data["weight_kg"]
        if weight < 45 or weight > 130:
            raise forms.ValidationError("Weight should be between 45 and 130 kg.")
        return weight
