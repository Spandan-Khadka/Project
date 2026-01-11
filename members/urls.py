from django.urls import path
from . import views

app_name = 'members'

urlpatterns = [
    path('',views.view1,name="Members"),
    path('details/<int:id>',views.details,name="Details"),
]