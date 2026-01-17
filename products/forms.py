from django import forms
from .models import Product, Order, OrderLine

class FormStyleMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({'class': 'form-input'})
            field.widget.attrs.update({'placeholder': field.label})


class ProductForm(FormStyleMixin, forms.ModelForm):
    class Meta:
        model = Product
        fields = ['category', 'title', 'slug', 'description', 'price', 'image', 'product_type']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'price': forms.NumberInput(attrs={'step': '0.01'}),
        }


class OrderForm(FormStyleMixin, forms.ModelForm):
    class Meta:
        model = Order
        fields = ['delivery_address']
        widgets = {
            'delivery_address': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Wpisz pełny adres dostawy oraz numer telefonu...'
            }),
        }


class OrderLineForm(FormStyleMixin, forms.ModelForm):
    class Meta:
        model = OrderLine
        fields = ['product', 'quantity', 'price']
        widgets = {
            'price': forms.NumberInput(attrs={'readonly': 'readonly'}),
        }