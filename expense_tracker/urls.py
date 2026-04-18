from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.urls import reverse_lazy

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("tracker.urls")),
]

# Customize admin site
admin.site.site_header = "Expense Tracker Admin"
admin.site.site_title = "Expense Tracker"
admin.site.index_title = "Welcome to Expense Tracker Admin"
