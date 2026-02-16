from django.urls import path # type: ignore
from.views import *

urlpatterns = [
    # path('compy/',compy)
    path('',emply_add,name="emp_add"),
    path('list/',emply_list,name="emp_list"),
    path('delete/<int:id>',delete_emply,name="delete_emp"),
    path('update/<int:id>',edit_emply,name="edit_emp"),
]