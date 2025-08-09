from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.utils import timezone
from django.db.models import Q
from .models import Todo
from .forms import TodoForm, UserRegistrationForm, TodoSearchForm


@login_required
def todo_list(request):
    """Display all todos for the current user with search and filtering."""
    search_form = TodoSearchForm(request.GET)
    todos = Todo.objects.filter(user=request.user)
    
    if search_form.is_valid():
        search = search_form.cleaned_data.get('search')
        priority_filter = search_form.cleaned_data.get('priority_filter')
        status_filter = search_form.cleaned_data.get('status_filter')
        
        if search:
            todos = todos.filter(
                Q(title__icontains=search) | Q(description__icontains=search)
            )
        
        if priority_filter:
            todos = todos.filter(priority=priority_filter)
        
        if status_filter:
            todos = todos.filter(status=status_filter)
    
    # Add days_overdue attribute for each todo
    for todo in todos:
        if hasattr(todo, 'days_until_due') and todo.days_until_due is not None and todo.days_until_due < 0:
            todo.days_overdue = abs(todo.days_until_due)
        else:
            todo.days_overdue = 0

    # Get statistics
    total_todos = Todo.objects.filter(user=request.user).count()
    completed_todos = Todo.objects.filter(user=request.user, is_completed=True).count()
    pending_todos = Todo.objects.filter(user=request.user, is_completed=False).count()
    overdue_todos = sum(1 for todo in todos if todo.is_overdue)
    
    context = {
        'todos': todos,
        'search_form': search_form,
        'total_todos': total_todos,
        'completed_todos': completed_todos,
        'pending_todos': pending_todos,
        'overdue_todos': overdue_todos,
    }
    return render(request, 'todo_app/todo_list.html', context)


@login_required
def todo_create(request):
    """Create a new todo."""
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            todo = form.save(commit=False)
            todo.user = request.user
            todo.save()
            messages.success(request, 'Todo created successfully!')
            return redirect('todo_list')
    else:
        form = TodoForm()
    
    return render(request, 'todo_app/todo_form.html', {'form': form, 'title': 'Create Todo'})


@login_required
def todo_update(request, pk):
    """Update an existing todo."""
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Todo updated successfully!')
            return redirect('todo_list')
    else:
        form = TodoForm(instance=todo)
    
    return render(request, 'todo_app/todo_form.html', {
        'form': form, 
        'todo': todo, 
        'title': 'Update Todo'
    })


@login_required
def todo_delete(request, pk):
    """Delete a todo."""
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    
    if request.method == 'POST':
        todo.delete()
        messages.success(request, 'Todo deleted successfully!')
        return redirect('todo_list')
    
    return render(request, 'todo_app/todo_confirm_delete.html', {'todo': todo})


@login_required
def todo_toggle_complete(request, pk):
    """Toggle the completion status of a todo."""
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    todo.is_completed = not todo.is_completed
    todo.save()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'is_completed': todo.is_completed,
            'completed_date': todo.completed_date.isoformat() if todo.completed_date else None
        })
    
    messages.success(request, f'Todo marked as {"completed" if todo.is_completed else "pending"}!')
    return redirect('todo_list')


@login_required
def todo_detail(request, pk):
    """Display detailed view of a todo."""
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    return render(request, 'todo_app/todo_detail.html', {'todo': todo})


def register(request):
    """User registration view."""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'todo_app/register.html', {'form': form})


@login_required
def dashboard(request):
    """Dashboard with todo statistics and recent todos."""
    user_todos = Todo.objects.filter(user=request.user)
    
    # Statistics
    total_todos = user_todos.count()
    completed_todos = user_todos.filter(is_completed=True).count()
    pending_todos = user_todos.filter(is_completed=False).count()
    overdue_todos = sum(1 for todo in user_todos.filter(is_completed=False) if todo.is_overdue)
    
    # Recent todos
    recent_todos = user_todos.order_by('-created_date')[:5]
    upcoming_todos = user_todos.filter(
        is_completed=False,
        due_date__gte=timezone.now()
    ).order_by('due_date')[:5]
    
    # Priority breakdown
    high_priority = user_todos.filter(priority='high', is_completed=False).count()
    medium_priority = user_todos.filter(priority='medium', is_completed=False).count()
    low_priority = user_todos.filter(priority='low', is_completed=False).count()
    
    context = {
        'total_todos': total_todos,
        'completed_todos': completed_todos,
        'pending_todos': pending_todos,
        'overdue_todos': overdue_todos,
        'recent_todos': recent_todos,
        'upcoming_todos': upcoming_todos,
        'high_priority': high_priority,
        'medium_priority': medium_priority,
        'low_priority': low_priority,
    }
    
    return render(request, 'todo_app/dashboard.html', context)
