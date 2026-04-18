from django.urls import path, reverse_lazy
from django.contrib.auth.views import LoginView
from .views import (
    DashboardView,
    ExpenseListView,
    ExpenseCreateView,
    SignUpView,
    logout_view,
)

urlpatterns = [
    path("", DashboardView.as_view(), name="dashboard"),
    path("expenses/", ExpenseListView.as_view(), name="expense_list"),
    path("add/", ExpenseCreateView.as_view(), name="add_expense"),
    path("login/", LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", logout_view, name="logout"),
    path("signup/", SignUpView.as_view(), name="signup"),
]
