import os
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
from django.utils.translation import gettext_lazy as _


def user_avatar_path(instance, filename):
    return f'avatars/user_{instance.username}/{filename}'


class UserAccount(AbstractUser):
    email = models.EmailField(_('email address'), unique=True)
    city = models.CharField(max_length=100, blank=True)
    address = models.TextField(blank=True)
    avatar = models.ImageField(
        upload_to=user_avatar_path, 
        null=True, 
        blank=True,
        verbose_name="Zdjęcie profilowe"
    )

    # Te pola zostawiamy z Twoim related_name, jeśli masz już migracje, 
    # ale w nowym projekcie z AUTH_USER_MODEL zazwyczaj nie są one wymagane.
    groups = models.ManyToManyField(
        Group,
        related_name='useraccount_set',
        blank=True,
        verbose_name=_('groups'),
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name='useraccount_permissions_set',
        blank=True,
        verbose_name=_('user permissions'),
    )

    class Meta:
        verbose_name = "Konto użytkownika"
        verbose_name_plural = "Konta użytkowników"

    def __str__(self):
        return f"{self.username} ({self.email})"