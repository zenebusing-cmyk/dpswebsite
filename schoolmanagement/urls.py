from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from students.views import home, student_login, student_logout, student_portal, marksheet_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('student-login/', student_login, name='student_login'),
    path('student-logout/', student_logout, name='student_logout'),
    path('student-portal/', student_portal, name='student_portal'),
    path('marksheet/<int:result_id>/', marksheet_view, name='marksheet_view'),
    path('', home, name='home'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
