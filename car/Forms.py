from django import forms
from django.template.defaultfilters import title
from django import forms
from .models import Car



class CarForm(forms.Form):
    brand=forms.CharField(max_length=70,widget=forms.TextInput(attrs={'class': 'form-control'}))
    model = forms.CharField(max_length=100,widget=forms.TextInput(attrs={'class': 'form-control'}))  # Malibu, X5
    year = forms.IntegerField(widget=forms.TextInput(attrs={'class': 'form-control'})) # 2024
    color = forms.CharField(max_length=50,widget=forms.TextInput(attrs={'class': 'form-control'}))  # Black, White
    price = forms.DecimalField(max_digits=12, decimal_places=2,widget=forms.TextInput(attrs={'class': 'form-control'}))
    mileage = forms.IntegerField(widget=forms.TextInput(attrs={'class': 'form-control'}))

    def save(self,commit=True,**cleaned_data):
        brand=self.cleaned_data.get('brand')
        model=self.cleaned_data.get('model')
        year=self.cleaned_data.get('year')
        color=self.cleaned_data.get('color')
        price=self.cleaned_data.get('price')
        mileage=self.cleaned_data.get('mileage')
        return Car.objects.create(
            brand=brand,
            model=model,
            year=year,
            color=color,
            price=price,
            mileage=mileage
        )

    def clean_brand(self):
        attr=self.cleaned_data.get('brand')
        if attr=='toyota':
            raise forms.ValidationError(f"Bizda {attr.upper()} brandi kiritilmaydi!!!")
        return attr

    def clean_model(self):
        data=self.cleaned_data.get('model')
        if data=='byd':
            raise forms.ValidationError(f"Bizda {data.upper()} model ruxsat yoq!!!")
        return data

    def clean(self):
        data = super().clean()

        year = data.get('year')
        mileage = data.get('mileage')

        if year and year < 2020:
            raise forms.ValidationError("Bizda 2020-yildan baland bo'lsin!!!")

        if mileage and mileage > 100:
            raise forms.ValidationError("O'zinda qosin!!!")

        return data

