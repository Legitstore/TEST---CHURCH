from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(CarouselItem)
admin.site.register(TubeVideoSermon)
admin.site.register(ChurchMember)
admin.site.register(Contact)
admin.site.register(Notification)
admin.site.register(PrayerRequest)

@admin.register(VisitorLog)
class VisitorLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'ip', 'path', 'timestamp')
    list_filter = ('timestamp', 'path', 'user')
    search_fields = ('ip', 'path', 'user__username')

@admin.register(AboutPost)
class AboutPostAdmin(admin.ModelAdmin):
    # list_display = ['pastor_name', 'snippet_preview']
    list_display = ['snippet_preview']

    def snippet_preview(self, obj):
        return obj.snippet(80)
    snippet_preview.short_description = 'Content Preview'


admin.site.register(AudioSermon)

class AudioSermonInline(admin.TabularInline):
    model = AudioSermon
    extra = 1

@admin.register(SermonSeries)
class SermonGroupAdmin(admin.ModelAdmin):
    list_display = ('title', 'date')
    inlines = [AudioSermonInline]