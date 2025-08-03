from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Include the listings app's URLs under the /api/ prefix
    path('api/', include('listings.urls')),
]