from django.urls import path
from .views import NoticeListView, NoticeCreateView, NoticeUpdateView, NoticeDeleteView

urlpatterns = [
    path('', NoticeListView.as_view(), name='notice_list'),
    path('add/', NoticeCreateView.as_view(), name='notice_create'),
    path('<int:pk>/change/', NoticeUpdateView.as_view(), name='notice_update'),
    path('<int:pk>/delete/', NoticeDeleteView.as_view(), name='notice_delete'),
]
