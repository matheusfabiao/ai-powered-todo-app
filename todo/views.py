from django.shortcuts import render, redirect, get_object_or_404
import ollama
from .models import TodoItem, AITodoItemSteps
from .forms import TodoItemForm
from uuid import uuid4
from utils.prompts import get_steps_ai_prompt

# Create your views here.
def index(request):
    todo_items = TodoItem.objects.all()
    context = {'todo_items': todo_items}
    return render(request, 'todo/index.html', context)


def add_todo(request):
    if request.method == "GET":
        form = TodoItemForm()
        context = {'form': form}
        return render(request, 'todo/add_todo.html', context)
    elif request.method == "POST":
        form = TodoItemForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data['title']
            description = form.cleaned_data['description']
            
            ai_todo_item_steps = AITodoItemSteps(steps=[])
            
            ai_prompt = get_steps_ai_prompt(title, description)
            
            response = ollama.chat(
                model="llama3.2:1b",
                messages=[
                    {"role": "user", "content": ai_prompt},
                ]
            )
            
            content = response["message"]["content"]
            
            ai_todo_item_steps = AITodoItemSteps.model_validate_json(content)
            
            TodoItem.objects.create(
                id=uuid4(),
                title=title,
                description=description,
                steps=[step for step in ai_todo_item_steps.steps],
            )

        return redirect('index')
    
    
def complete_todo(request, todo_id):
    todo_item = get_object_or_404(TodoItem, id=todo_id)
    todo_item.completed = True
    todo_item.save()
    return redirect('index')


def delete_todo(request, todo_id):
    todo_item = get_object_or_404(TodoItem, id=todo_id)
    todo_item.delete()
    return redirect('index')
