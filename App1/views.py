from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from .models import Post
from django.urls import reverse_lazy

class PostListview(ListView):
    model=Post
    template_name='post_list.html'
    context_object_name='posts'

class PostDetailview(DetailView):
    model=Post
    template_name='post_detail.html'
    context_object_name='post'

class PostCreateView(CreateView):
    model=Post
    template_name='post_form.html'
    fields=['title','content']

class PostUpdateView(UpdateView):
    model=Post
    template_name='post_form.html'
    fields=['title','content']

class PostDeleteView(DeleteView):
    model=Post
    template_name='post_conform_delete.html'
    success_url=reverse_lazy('post_list')