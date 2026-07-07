from django.contrib import admin

from social_links.models import SocialLink


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('platform', 'platform_link', 'is_active', 'created_at',)
    search_fields = ('platform',)