from django.db import models


class AboutUs(models.Model):
    heading = models.CharField(max_length=15)
    description = models.TextField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'About Us'

    def __str__(self):
        return self.heading
