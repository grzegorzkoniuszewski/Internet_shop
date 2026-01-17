from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import ListView, DetailView, CreateView
from django.forms import inlineformset_factory
from django.http import JsonResponse

from .models import Product, Order, OrderLine, Category
from .forms import ProductForm, OrderForm

class HomeView(ListView):
    model = Product
    template_name = 'home.html'
    context_object_name = 'products'

    def get_queryset(self):
        return Product.objects.all().order_by('-created_at')[:6]

def get_product_price(request):
    product_id = request.GET.get('id')
    try:
        product = Product.objects.get(id=product_id)
        return JsonResponse({'price': str(product.price)})
    except (Product.DoesNotExist, ValueError):
        return JsonResponse({'price': '0.00'}, status=404)

class ProductListView(ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset().select_related('category', 'author')
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        return queryset

class CategoryDetailView(ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        self.category = get_object_or_404(Category, slug=self.kwargs['slug'])
        return Product.objects.filter(category=self.category)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_category'] = self.category
        return context

class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'
    slug_url_kwarg = 'slug'

class ProductCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'add_product.html'
    success_message = "Produkt został pomyślnie dodany."

    def form_valid(self, form):
        if hasattr(self.request.user, 'author'):
            form.instance.author = self.request.user.author
        return super().form_valid(form)

    def get_success_url(self):
        return self.object.get_absolute_url()

class OrderCreateView(LoginRequiredMixin, CreateView):
    model = Order
    form_class = OrderForm
    template_name = 'order_create.html'

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        OrderLineFormSet = inlineformset_factory(
            Order, OrderLine,
            fields=('product', 'quantity', 'price'),
            extra=1, can_delete=True
        )
        if self.request.method == 'POST':
            data['formset'] = OrderLineFormSet(self.request.POST)
        else:
            data['formset'] = OrderLineFormSet()
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context['formset']
        if formset.is_valid():
            self.object = form.save(commit=False)
            self.object.user = self.request.user
            self.object.save()
            formset.instance = self.object
            formset.save()
            messages.success(self.request, "Zamówienie zostało złożone!")
            return redirect('order_summary', order_id=self.object.id)
        else:
            return self.render_to_response(self.get_context_data(form=form))

class OrderSummaryView(LoginRequiredMixin, DetailView):
    model = Order
    template_name = 'order_summary.html'
    context_object_name = 'order'
    pk_url_kwarg = 'order_id'

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)