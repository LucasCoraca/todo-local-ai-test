from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TodoViewSet, todo_list, todo_create, todo_update, todo_delete, todo_detail, index, category_list, category_create, category_delete, login_view, register_view, logout_view

router = DefaultRouter()
router.register(r'todos', TodoViewSet, basename='todo')

urlpatterns = [
    path('', index, name='index'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
    path('api/todos/', todo_list, name='todo-list'),
    path('api/todos/create/', todo_create, name='todo-create'),
    path('api/todos/<int:pk>/', todo_detail, name='todo-detail'),
    path('api/todos/<int:pk>/update/', todo_update, name='todo-update'),
    path('api/todos/<int:pk>/delete/', todo_delete, name='todo-delete'),
    path('api/categories/', category_list, name='category-list'),
    path('api/categories/create/', category_create, name='category-create'),
    path('api/categories/<int:pk>/delete/', category_delete, name='category-delete'),
]
