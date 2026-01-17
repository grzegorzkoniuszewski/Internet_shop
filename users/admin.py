from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.safestring import mark_safe
from .models import UserAccount


class UserAdmin(BaseUserAdmin):
    model = UserAccount

    readonly_fields = ('avatar_preview_large',)

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Dane osobowe',
         {'fields': ('first_name', 'last_name', 'email', 'city', 'address', 'avatar', 'avatar_preview_large')}),
        ('Uprawnienia', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Ważne daty', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'city', 'address', 'avatar'),
        }),
    )

    list_display = ('avatar_thumbnail', 'username', 'email', 'city', 'is_staff')
    list_display_links = ('avatar_thumbnail', 'username')  # Kliknięcie w miniaturkę też otwiera edycję
    search_fields = ('username', 'email', 'city')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'city')
    ordering = ('username',)

    def avatar_thumbnail(self, obj):
        if obj.avatar:
            return mark_safe(
                f'<img src="{obj.avatar.url}" width="35" height="35" style="border-radius: 50%; object-fit: cover;" />')
        return mark_safe('<span style="color: #999;">Brak</span>')

    avatar_thumbnail.short_description = 'Foto'

    def avatar_preview_large(self, obj):
        if obj.avatar:
            return mark_safe(f'<img src="{obj.avatar.url}" width="150" style="border-radius: 10px;" />')
        return "Brak wgranego zdjęcia profilowego."

    avatar_preview_large.short_description = 'Podgląd awatara'


admin.site.register(UserAccount, UserAdmin)