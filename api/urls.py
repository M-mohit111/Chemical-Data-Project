from django.urls import path
from .views import EquipmentProcessView, export_equipment_pdf

urlpatterns = [
    path('process-csv/', EquipmentProcessView.as_view(), name='process-csv'),
    path('export-pdf/', export_equipment_pdf, name='export-pdf'),
]