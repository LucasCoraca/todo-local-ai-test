from django.shortcuts import render, redirect
from django.utils.translation import gettext
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated
from .models import Todo, Category
from .serializers import TodoSerializer, CategorySerializer

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def index(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    return render(request, 'todos/index.html', {
        'translations': {
            'Todo_App': gettext('Todo App'),
            'Filter_by_Category': gettext('Filter by Category'),
            'All': gettext('All'),
            'Add_new_category_...': gettext('Add new category. ..'),
            'Add_Category': gettext('Add Category'),
            'Add_a_new_todo_...': gettext('Add a new todo. ..'),
            'No_Category': gettext('No Category'),
            'Add': gettext('Add'),
            'No_todos_yet_Add_one_above_': gettext('No todos yet. Add one above!'),
            'Edit': gettext('Edit'),
            'Delete': gettext('Delete'),
            'Save': gettext('Save'),
            'Cancel': gettext('Cancel'),
            'Select_Language': gettext('Select Language'),
            'English': gettext('English'),
            'Español': gettext('Español'),
            'Português': gettext('Português'),
            'Français': gettext('Français'),
            'Deutsch': gettext('Deutsch'),
            'Italiano': gettext('Italiano'),
            'Nederlands': gettext('Nederlands'),
            'Русский': gettext('Русский'),
            '日本語': gettext('日本語'),
            '中文': gettext('中文'),
            'Welcome': gettext('Welcome'),
            'Logout': gettext('Logout'),
            'Login': gettext('Login'),
            'Register': gettext('Register'),
        }
    })

class TodoViewSet(viewsets.ModelViewSet):
    serializer_class = TodoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Todo.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

@api_view(['GET'])
def todo_list(request):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)

    category_id = request.GET.get('category', None)
    if category_id:
        todos = Todo.objects.filter(user=request.user, category_id=category_id)
    else:
        todos = Todo.objects.filter(user=request.user)
    serializer = TodoSerializer(todos, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def todo_create(request):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)

    category_id = request.data.get('category', None)
    if category_id:
        try:
            category = Category.objects.get(pk=category_id, user=request.user)
            request.data['category'] = category_id
        except Category.DoesNotExist:
            return Response({'error': 'Category not found'}, status=status.HTTP_400_BAD_REQUEST)

    serializer = TodoSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def todo_update(request, pk):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)

    try:
        todo = Todo.objects.get(pk=pk, user=request.user)
    except Todo.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    # Only update fields that are provided in the request
    data = request.data.copy()
    if 'title' not in data or data['title'] == '':
        data['title'] = todo.title
    if 'description' not in data or data['description'] == '':
        data['description'] = todo.description
    if 'completed' not in data:
        data['completed'] = todo.completed
    if 'category' not in data:
        data['category'] = todo.category.id if todo.category else None

    serializer = TodoSerializer(todo, data=data, context={'request': request})
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def todo_detail(request, pk):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)

    try:
        todo = Todo.objects.get(pk=pk, user=request.user)
        serializer = TodoSerializer(todo)
        return Response(serializer.data)
    except Todo.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
def todo_delete(request, pk):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)

    try:
        todo = Todo.objects.get(pk=pk, user=request.user)
    except Todo.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    todo.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
def category_list(request):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)

    categories = Category.objects.filter(user=request.user)
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def category_create(request):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)

    serializer = CategorySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def category_delete(request, pk):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)

    try:
        category = Category.objects.get(pk=pk, user=request.user)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    category.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
