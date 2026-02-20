from django.contrib import admin
from django.urls import path
from Subcontainer import views
from django.conf import settings
from django.conf.urls.static import static
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', views.index, name='index'),
    path('add/', views.add_hostel, name='add_hostel'),
   
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('hostel-dashboard/', views.hostel_dashboard, name='hostel_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('edit-user/<int:user_id>/', views.edit_user, name='edit_user'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('edit-hostel/<int:hostel_id>/', views.edit_hostel, name='edit_hostel'),
    path('delete-hostel/<int:hostel_id>/', views.delete_hostel, name='delete_hostel'),
    path('book-hostel/<int:hostel_id>/', views.book_hostel, name='book_hostel'),
    # path('logout/', views.logout_view, name='logout'),
     


]



if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
