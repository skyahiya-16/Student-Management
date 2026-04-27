from django.urls import path
from . import views
urlpatterns = [
    path("",views.login_view,name="login"),
    path('logout/', views.logout_view, name='logout'),
    path("dashboard/",views.dashboard,name="dashboard"),
    path("form/",views.form,name="form"),
    path('excel-import/', views.excel_import, name='excel_import'),
    path('update-student/<int:student_id>/', views.update_student, name='update_student'),
    path("delete/<int:id>/", views.delete_student, name="delete_student"),
    path("download/<int:id>/", views.download_form, name="download_form"),
]