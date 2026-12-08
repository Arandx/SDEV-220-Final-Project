from django.urls import path
from . import views

urlpatterns = [
    path('', views.cat_gallery, name='cat_gallery'),
    path('<int:cat_id>/', views.cat_detail, name='cat_detail'),
    path('add/', views.add_cat, name='add_cat'),
    path('<int:cat_id>/medications/add', views.assign_medication, name='assign_medication'),
    path('<int:cat_id>/medical_history/add', views.add_medical_record, name='add_medical_record'),
]