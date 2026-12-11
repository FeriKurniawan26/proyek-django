from django.contrib import admin
from django.urls import path, include
<<<<<<< HEAD
from django.contrib.auth import views
from blog import views as blog_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/login/', views.LoginView.as_view(), name='login'),
    path('accounts/logout/', blog_views.custom_logout, name='logout'),
=======
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
>>>>>>> 4481dc479c561b3b35411854b4ba44ce2c7c6ac5
    path('', include('blog.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)