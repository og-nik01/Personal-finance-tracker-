from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Authentication APIs -> /api/register, /api/login, /api/token/refresh
    path('api/', include('accounts.urls')),

    # Transaction APIs -> /api/transactions, /api/transactions/<id>/
    path('api/', include('transactions.urls')),

    # Budget APIs -> /api/budgets, /api/budgets/<id>/
    path('api/', include('budgets.urls')),

    # Reports APIs -> /api/reports/monthly, /api/reports/export/pdf, /api/reports/export/csv
    path('api/reports/', include('reports.urls')),
]
