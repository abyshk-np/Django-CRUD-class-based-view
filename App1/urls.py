from django.urls import path
# from .import views
from .views import PostListview,PostDetailview,PostCreateView,PostUpdateView,PostDeleteView


urlpatterns = [
    path('',PostListview.as_view(),name='post_list'),
    path('post/<int:pk>/',PostDetailview.as_view(),name='post_detail'),
    path('post/new/',PostCreateView.as_view(),name='post_new'),
    path('post/<int:pk>/edit/',PostUpdateView.as_view(),name='post_edit'),
    path('post/<int:pk>/delete/',PostDeleteView.as_view(),name='post_delete'),

]
