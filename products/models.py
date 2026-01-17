from django.db import models
from django.conf import settings
from django.utils.text import slugify
from django.urls import reverse
from django.utils import timezone
from django.core.validators import MinValueValidator
from django.utils.translation import gettext_lazy as _

class Category(models.Model):
    name = models.CharField(_("Nazwa"), max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    parent = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='subcategories',
        verbose_name=_("Kategoria nadrzędna")
    )

    class Meta:
        verbose_name = _("Kategoria")
        verbose_name_plural = _("Kategorie")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    # POPRAWIONE: Dopasowane do name='category_detail' w urls.py
    def get_absolute_url(self):
        return reverse('category_detail', kwargs={'slug': self.slug})

    def __str__(self):
        return self.name


class Author(models.Model):
    first_name = models.CharField(_("Imię"), max_length=50)
    last_name = models.CharField(_("Nazwisko"), max_length=50)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    bio = models.TextField(_("Biogram"), blank=True)

    class Meta:
        verbose_name = _("Autor")
        verbose_name_plural = _("Autorzy")
        ordering = ['last_name', 'first_name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.first_name} {self.last_name}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Product(models.Model):
    PRODUCT_TYPE_CHOICES = (
        ('physical', _('Produkt fizyczny')),
        ('digital', _('Produkt cyfrowy')),
    )

    title = models.CharField(_("Tytuł"), max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(_("Opis"))
    image = models.ImageField(_("Zdjęcie"), upload_to='products/%Y/%m/%d/', blank=True, null=True)
    price = models.DecimalField(
        _("Cena"),
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    product_type = models.CharField(_("Typ produktu"), max_length=10, choices=PRODUCT_TYPE_CHOICES)
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name='products', verbose_name=_("Kategoria")
    )
    author = models.ForeignKey(
        Author, on_delete=models.SET_NULL, null=True, blank=True, related_name='products', verbose_name=_("Autor")
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Produkt")
        verbose_name_plural = _("Produkty")
        ordering = ['-created_at']
        indexes = [models.Index(fields=['slug'])]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('product_detail', kwargs={'slug': self.slug})

    def __str__(self):
        return self.title


class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', _('Oczekujące')),
        ('completed', _('Zrealizowane')),
        ('shipped', _('Wysłane')),
        ('cancelled', _('Anulowane')),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders'
    )
    delivery_address = models.TextField(_("Adres dostawy"))
    order_date = models.DateTimeField(_("Data zamówienia"), default=timezone.now)
    status = models.CharField(_("Status"), max_length=10, choices=STATUS_CHOICES, default='pending')

    class Meta:
        verbose_name = _("Zamówienie")
        verbose_name_plural = _("Zamówienia")
        ordering = ['-order_date']

    def __str__(self):
        return f"Zamówienie {self.id} - {self.user.username}"

    @property
    def total_cost(self):
        return sum(line.subtotal for line in self.lines.all())


class OrderLine(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='lines')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name=_("Produkt"))
    quantity = models.PositiveIntegerField(_("Ilość"), default=1)
    price = models.DecimalField(_("Cena w momencie zakupu"), max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = _("Pozycja zamówienia")
        verbose_name_plural = _("Pozycje zamówienia")

    @property
    def subtotal(self):
        return self.price * self.quantity

    def __str__(self):
        return f"{self.quantity} × {self.product.title}"