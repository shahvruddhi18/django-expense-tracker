from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages
from .models import Expense
from .forms import ExpenseForm
from django.db import models


def expense_list(request):
    search = request.GET.get('search', '')

    expenses = Expense.objects.all().order_by('-date')

    if search:
     expenses = expenses.filter(
        models.Q(title__icontains=search) |
        models.Q(category__icontains=search) |
        models.Q(description__icontains=search)
    )

    paginator = Paginator(expenses, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'expenses/expense_list.html', {
        'page_obj': page_obj,
        'search': search
    })


def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Expense added successfully!')
            return redirect('expense_list')
    else:
        form = ExpenseForm()

    return render(request, 'expenses/expense_form.html', {'form': form})


def edit_expense(request, id):
    expense = get_object_or_404(Expense, id=id)

    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)

        if form.is_valid():
            form.save()
            messages.success(request, 'Expense updated successfully!')
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)

    return render(request, 'expenses/expense_form.html', {'form': form})


def delete_expense(request, id):
    expense = get_object_or_404(Expense, id=id)

    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted successfully!')
        return redirect('expense_list')

    return render(request, 'expenses/expense_confirm_delete.html', {
        'expense': expense
    })


def mark_paid(request, id):
    expense = get_object_or_404(Expense, id=id)

    if request.method == 'POST':
        expense.is_paid = not expense.is_paid
        expense.save()
        messages.success(request, 'Payment status updated!')

    return redirect('expense_list')