import csv
import io
from datetime import date

import pandas as pd
from django.db.models import Sum
from django.http import HttpResponse
from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

from transactions.models import Transaction


def _get_month_year(request):
    today = date.today()
    month = int(request.query_params.get('month', today.month))
    year = int(request.query_params.get('year', today.year))
    return month, year


def _monthly_queryset(user, month, year):
    return Transaction.objects.filter(user=user, date__month=month, date__year=year)


class MonthlyReportView(APIView):
    """
    GET /api/reports/monthly?month=7&year=2026
    Returns total income, total expense, net balance, and a category-wise breakdown.
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        month, year = _get_month_year(request)
        qs = _monthly_queryset(request.user, month, year)

        income = qs.filter(type=Transaction.TransactionType.INCOME).aggregate(total=Sum('amount'))['total'] or 0
        expense = qs.filter(type=Transaction.TransactionType.EXPENSE).aggregate(total=Sum('amount'))['total'] or 0

        category_breakdown = list(
            qs.filter(type=Transaction.TransactionType.EXPENSE)
            .values('category')
            .annotate(total=Sum('amount'))
            .order_by('-total')
        )

        return Response({
            'month': month,
            'year': year,
            'total_income': income,
            'total_expense': expense,
            'net_balance': income - expense,
            'category_breakdown': category_breakdown,
        })


class ExportPDFView(APIView):
    """GET /api/reports/export/pdf?month=7&year=2026 -> downloads a PDF report."""
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        month, year = _get_month_year(request)
        qs = _monthly_queryset(request.user, month, year).order_by('date')

        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        elements = [
            Paragraph(f'Monthly Expense Report - {month}/{year}', styles['Title']),
            Spacer(1, 12),
        ]

        income = qs.filter(type=Transaction.TransactionType.INCOME).aggregate(total=Sum('amount'))['total'] or 0
        expense = qs.filter(type=Transaction.TransactionType.EXPENSE).aggregate(total=Sum('amount'))['total'] or 0
        elements.append(Paragraph(f'Total Income: {income} | Total Expense: {expense} | Net: {income - expense}', styles['Normal']))
        elements.append(Spacer(1, 12))

        data = [['Date', 'Type', 'Category', 'Amount', 'Description']]
        for t in qs:
            data.append([str(t.date), t.type, t.category, str(t.amount), t.description])

        table = Table(data, repeatRows=1)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f2f2f2')]),
        ]))
        elements.append(table)

        doc.build(elements)
        buffer.seek(0)

        response = HttpResponse(buffer, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="report_{month}_{year}.pdf"'
        return response


class ExportCSVView(APIView):
    """GET /api/reports/export/csv?month=7&year=2026 -> downloads a CSV report."""
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        month, year = _get_month_year(request)
        qs = _monthly_queryset(request.user, month, year).order_by('date')

        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="report_{month}_{year}.csv"'

        writer = csv.writer(response)
        writer.writerow(['Date', 'Type', 'Category', 'Amount', 'Description'])
        for t in qs:
            writer.writerow([t.date, t.type, t.category, t.amount, t.description])

        return response


class ExportExcelView(APIView):
    """GET /api/reports/export/excel?month=7&year=2026 -> downloads an Excel (.xlsx) report."""
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        month, year = _get_month_year(request)
        qs = _monthly_queryset(request.user, month, year).order_by('date')

        df = pd.DataFrame(list(qs.values('date', 'type', 'category', 'amount', 'description')))

        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name=f'{month}-{year}')
        buffer.seek(0)

        response = HttpResponse(
            buffer,
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        )
        response['Content-Disposition'] = f'attachment; filename="report_{month}_{year}.xlsx"'
        return response
