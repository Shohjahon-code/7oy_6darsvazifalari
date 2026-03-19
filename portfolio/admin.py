from django.contrib import admin
from .models import Skill, Project, Plan


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'level', 'order')
    ordering = ('order',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'is_featured', 'created_at')
    list_filter = ('status', 'is_featured')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'target_date', 'order')
    list_filter = ('status', 'category')
