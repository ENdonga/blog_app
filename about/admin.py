from django.contrib import admin

from about.models import AboutUs


@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('heading', 'created_at', 'updated_at')

    def has_add_permission(self, request):
        count = AboutUs.objects.all().count()
        if count == 0:
            return True
        return False
