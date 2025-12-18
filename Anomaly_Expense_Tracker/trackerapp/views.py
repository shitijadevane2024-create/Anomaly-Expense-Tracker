from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render,redirect,get_object_or_404
from .models import expense
from .froms import expenseForm

# Create your views here.
def home(request):
    return render(request, 'home.html')

def dashboard(request):
    return render(request, 'tracker/dashboard.html')
\

def expenses(request):
    if request.method == 'POST':   
        exp = expenseForm(request.POST)
        if exp.is_valid():
            exp.save()  
            return redirect('expenses')
    else:
        exp = expense.objects.all()
        context = {
            'expenses': exp
        }
        return render(request, 'tracker/expenses.html',context)


def add_expense(request):
    if request.method == 'POST':
        form = expenseForm(request.POST)   # no instance → new object
        if form.is_valid():
            form.save()   # creates a new Student record
            return redirect('tracker:expenses_list')
        else:
            return HttpResponse('Invalid Data')
    else:
        form = expenseForm()
        context = {
            'form': form
        }
        return render(request, 'tracker/add_expense.html',context)


def edit_expense(request, id):
    a = get_object_or_404(expense, id=id)
    if request.method == 'POST':
        form = expenseForm(request.POST,instance=a)   # no instance → new object
        if form.is_valid():
            form.save()   # creates a new Student record
            return redirect('tracker:expenses_list')
        else:
            return HttpResponse('Invalid Data')
    else:
        form = expenseForm(instance=a)
        context = {
            'form': form
        }
        return render(request, 'tracker/edit_expense.html',context)



def delete_expense(request, id):
    a = get_object_or_404(expense, id=id)
    a.delete()
    return redirect('tracker:expenses_list')

