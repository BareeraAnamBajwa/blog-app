from django.urls import path 
from . import views

urlpatterns = [
    path('',views.Post_list, name = 'Post_list'),
    path('<slug:slug>/',views.post_detail, name = 'Post_detail'),
    path('<slug:slug>/edit/', views.post_edit, name='Post_edit'),     
    path('<slug:slug>/delete/', views.post_delete, name='Post_delete'),
]
