from rest_framework import generics, permissions

from .models import Transaction
from .serializers import TransactionSerializer


class TransactionListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/transactions  -> list the logged-in user's transactions
                                (optional query params: ?type=income|expense&category=Food&month=7&year=2026)
    POST /api/transactions  -> create a new transaction for the logged-in user
    """
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = Transaction.objects.filter(user=self.request.user)

        tx_type = self.request.query_params.get('type')
        category = self.request.query_params.get('category')
        month = self.request.query_params.get('month')
        year = self.request.query_params.get('year')

        if tx_type:
            qs = qs.filter(type=tx_type)
        if category:
            qs = qs.filter(category__iexact=category)
        if month:
            qs = qs.filter(date__month=month)
        if year:
            qs = qs.filter(date__year=year)
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TransactionDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    PUT/PATCH /api/transactions/<id>  -> update a transaction
    DELETE    /api/transactions/<id>  -> delete a transaction
    """
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Transaction.objects.filter(user=self.request.user)
