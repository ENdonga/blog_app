from django.db import models


class SocialLink(models.Model):
    platform = models.CharField(max_length=50, unique=True)
    platform_link = models.URLField(max_length=255, unique=True)
    is_active = models.BooleanField(default=True)
    icon = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('platform',)

    def __str__(self):
        return self.platform
