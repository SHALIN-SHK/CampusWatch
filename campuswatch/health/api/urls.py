from django.urls import path
from django.urls import re_path
from . import views

urlpatterns = [
    path('', views.getRoutes, name='api-routes'),
    path('healthproblems/', views.getHealths, name='health-list'),
    path('healthproblems/<int:pk>/', views.getHealth, name='health-detail'),
    re_path(r'^(?P<version>v1|v2)/profile/$', views.user_profiles, name='user-list-versioned'),
    re_path(r'^(?P<version>v1|v2)/profile/(?P<pk>[0-9]+)/$', views.user_profile,name='user-profile-versioned')
]
