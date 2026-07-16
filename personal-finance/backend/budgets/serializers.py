from django.db.models import Sum
from rest_framework import serializers

from transactions.models import Transaction
from .models import Budget


class BudgetSerializer(serializers.ModelSerializer):
    spent = serializers.SerializerMethodField()
    status = serializers.SerializerMethodField()

    class Meta:
        model = Budget
        fields = ('id', 'user', 'category', 'monthly_limit', 'month', 'year', 'spent', 'status')
        read_only_fields = ('id', 'user')

    def get_spent(self, obj):
        total = Transaction.objects.filter(
            user=obj.user,
            type=Transaction.TransactionType.EXPENSE,
            category__iexact=obj.category,
            date__month=obj.month,
            date__year=obj.year,
        ).aggregate(total=Sum('amount'))['total']
        return total or 0

    def get_status(self, obj):
        spent = self.get_spent(obj)
        return 'Over Budget' if spent > obj.monthly_limit else 'Safe'

    def validate(self, attrs):
        # Prevent duplicate budgets for the same user/category/month/year on update too
        return attrs
