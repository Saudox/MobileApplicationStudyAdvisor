from django.urls import path, re_path
from .views import RecommendationView, EligibilityView, PrerequisiteTreeView, StatsView, AIChatView

urlpatterns = [
    path('recommend/', RecommendationView.as_view(), name='advisor-recommend'),
    path('eligible/', EligibilityView.as_view(), name='advisor-eligible'),
    re_path(r'^prerequisites/(?P<code>[a-z][a-z0-9_]*)/$', PrerequisiteTreeView.as_view(), name='advisor-prereq-tree'),
    path('stats/', StatsView.as_view(), name='advisor-stats'),
    path('ai-chat/', AIChatView.as_view(), name='advisor-ai-chat'),
]
