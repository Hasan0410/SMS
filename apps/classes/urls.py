from django.urls import path
from .views import ClassListView, ClassCreateView, ClassUpdateView, ClassDeleteView

urlpatterns = [
    path('', ClassListView.as_view(), name='class_list'),
    path('add/', ClassCreateView.as_view(), name='class_create'),
    path('<int:pk>/change/', ClassUpdateView.as_view(), name='class_update'),
    path('<int:pk>/delete/', ClassDeleteView.as_view(), name='class_delete'),
]
