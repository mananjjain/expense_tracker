from django.views.generic import ListView, CreateView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.db.models import Sum
from django.db.models.functions import TruncMonth
from django.views.generic.edit import FormView
from .models import Expense, Category


def logout_view(request):
    logout(request)
    return redirect("login")


class SignUpView(FormView):
    template_name = "signup.html"
    form_class = UserCreationForm
    success_url = reverse_lazy("dashboard")

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(self.success_url)


class ExpenseListView(LoginRequiredMixin, ListView):
    model = Expense
    template_name = "expense_list.html"
    paginate_by = 20
    login_url = "login"

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user).order_by("-date")


class ExpenseCreateView(LoginRequiredMixin, CreateView):
    model = Expense
    template_name = "expense_form.html"
    fields = ["title", "amount", "category", "date"]
    success_url = reverse_lazy("dashboard")
    login_url = "login"

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["category"].queryset = Category.objects.filter(
            user=self.request.user
        )
        return form


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard.html"
    login_url = "login"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        expenses = Expense.objects.filter(user=self.request.user)
        monthly = (
            expenses.annotate(month=TruncMonth("date"))
            .values("month")
            .annotate(total=Sum("amount"))
            .order_by("month")
        )
        total = expenses.aggregate(total=Sum("amount"))
        recent_expenses = expenses.order_by("-date")[:5]
        context.update(
            {
                "monthly": monthly,
                "total": total,
                "recent_expenses": recent_expenses,
            }
        )
        return context
