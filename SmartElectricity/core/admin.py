from django.contrib import admin
from .models import Profile, Meter, Reading, Alert
admin.site.register(Profile)
admin.site.register(Meter)
admin.site.register(Reading)
admin.site.register(Alert)
