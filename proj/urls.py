from django.urls import path, include
import debug_toolbar
from . import views

urlpatterns = [
    path('__debug__/', include(debug_toolbar.urls)),
    path('', views.index),
]
