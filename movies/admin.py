from django.contrib import admin

from movies.models import Move


@admin.register(Move)
class MoveAdmin(admin.ModelAdmin):
    model = Move
    list_display = ("title", "release_data", "genre", "resume")