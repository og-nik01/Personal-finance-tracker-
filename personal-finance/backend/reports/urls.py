from django.urls import path

from .views import MonthlyReportView, ExportPDFView, ExportCSVView, ExportExcelView

urlpatterns = [
    path('monthly', MonthlyReportView.as_view(), name='report-monthly'),
    path('export/pdf', ExportPDFView.as_view(), name='report-export-pdf'),
    path('export/csv', ExportCSVView.as_view(), name='report-export-csv'),
    path('export/excel', ExportExcelView.as_view(), name='report-export-excel'),
]
