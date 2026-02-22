from django.shortcuts import render
from django.db.models import Sum, Avg, Count, F, Q
from core.models import *
# Create your views here.
def dashboard_view(request):
    stats = Project.objects.aggregate(
        total_budget=Sum('budget'),
        avg_budget=Avg('budget'),
        project_count=Count('id')
    )

    recent_assets = Asset.objects.select_related('assigned_to').all()[:5]

    department_costs = Department.objects.annotate(
        total_asset_cost=Sum('users__assets__cost')
    ).order_by(F('total_asset_cost').desc(nulls_last=True))

    context = {
        'stats': stats,
        'recent_assets': recent_assets,
        'department_costs': department_costs,
    }

    return render(request, 'core/dashboard.html', context)