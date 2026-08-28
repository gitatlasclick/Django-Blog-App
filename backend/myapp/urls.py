from django.contrib import admin
from django.urls import path, include  # include رو حتماً اضافه کن

urlpatterns = [
    path('admin/', admin.site.urls),  # آدرس پنل ادمین
    
    # هر آدرسی که با 'first/' شروع بشه رو به first/urls.py بفرست
    path('', include('first.urls')),  # این یعنی آدرس خالی (بدون پیشوند)
    # یا می‌تونی بنویسی: path('first/', include('first.urls'))
]