from django.contrib import admin
from .models import GovernmentService, ServiceRequirement

class RequirementInline(admin.TabularInline):
    model = ServiceRequirement
    extra = 0

@admin.register(GovernmentService)
class GovernmentServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "state", "department", "last_verified", "is_active")
    search_fields = ("name", "description", "department")
    list_filter = ("state", "is_active")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [RequirementInline]

admin.site.register(ServiceRequirement)
