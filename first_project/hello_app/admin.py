from django.contrib import admin
from .models import *

admin.site.register(Client)
admin.site.register(Flight)
admin.site.register(Hotel)
admin.site.register(Tour)
admin.site.register(Reviews)