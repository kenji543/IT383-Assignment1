from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, TemplateView, DetailView, UpdateView
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Avg, Count, F, Q
from core.models import *
from core.forms import RegisterForm


# ── Mixin: staff (admin) only ──────────────────────────────────────────────
class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff


# ── Public: Home ──────────────────────────────────────────────────────────
class HomeView(TemplateView):
    template_name = 'core/home.html'



def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'core/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')



class AssetListView(LoginRequiredMixin, ListView):
    model = Asset
    template_name = 'core/asset_list.html'
    context_object_name = 'assets'

    def get_queryset(self):
        return Asset.objects.annotate(
            repair_total=Sum('maintenance_logs__cost')
        )



class AssetDetailView(AdminRequiredMixin, DetailView):
    model = Asset
    template_name = 'core/asset_detail.html'
    context_object_name = 'asset'

    def get_queryset(self):
        return Asset.objects.prefetch_related('maintenance_logs')


class MaintenanceCreateView(AdminRequiredMixin, CreateView):
    model = MaintenanceLog
    fields = ['description', 'cost', 'date_repaired']
    template_name = 'core/maintenance_form.html'

    def form_valid(self, form):
        asset = get_object_or_404(Asset, pk=self.kwargs['pk'])
        form.instance.asset = asset
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('asset_list')


class AssetCreateView(AdminRequiredMixin, CreateView):
    model = Asset
    fields = ['name', 'serial_number', 'cost', 'assigned_to']
    template_name = 'core/asset_form.html'
    success_url = reverse_lazy('asset_list')


class AssetUpdateView(AdminRequiredMixin, UpdateView):
    model = Asset
    fields = ['name', 'serial_number', 'cost', 'assigned_to']
    template_name = 'core/asset_form.html'
    success_url = reverse_lazy('asset_list')



@login_required
def dashboard_view(request):
    stats = Project.objects.aggregate(
        total_budget=Sum('budget'),
        avg_budget=Avg('budget'),
        project_count=Count('id')
    )

    recent_assets = Asset.objects.select_related('assigned_to').all()

    department_costs = Department.objects.annotate(
        total_asset_cost=Sum('users__assets__cost')
    ).order_by(F('total_asset_cost').desc(nulls_last=True))

    context = {
        'stats': stats,
        'recent_assets': recent_assets,
        'department_costs': department_costs,
    }

    return render(request, 'core/dashboard.html', context)