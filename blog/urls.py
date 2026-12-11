from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/new/', views.post_new, name='post_new'),
    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
<<<<<<< HEAD
    path('post/<int:pk>/comment/', views.add_comment_to_post, name='add_comment_to_post'),
=======
>>>>>>> 4481dc479c561b3b35411854b4ba44ce2c7c6ac5
]