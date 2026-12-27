from django.urls import path, re_path
from .views import CourseListView, CourseDetailView, CategoryListView

urlpatterns = [
    path('', CourseListView.as_view(), name='course-list'),
    path('categories/', CategoryListView.as_view(), name='category-list'),
    re_path(r'^(?P<code>[a-z][a-z0-9_]*)/$', CourseDetailView.as_view(), name='course-detail'),
]
