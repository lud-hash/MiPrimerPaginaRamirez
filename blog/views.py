from django.shortcuts import render
from .models import Autor, Categoria, Post
from .forms import AutorForm, CategoriaForm, PostForm
def inicio(request): return render(request, 'blog/inicio.html')
def agregar_autor(request):
    form = AutorForm(request.POST or None)
    if form.is_valid():
        Autor.objects.create(**form.cleaned_data)
        return render(request, 'blog/inicio.html', {'mensaje': 'Autor Guardado'})
    return render(request, 'blog/form_generico.html', {'form': form, 'titulo': 'Nuevo Autor'})
def agregar_categoria(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        Categoria.objects.create(**form.cleaned_data)
        return render(request, 'blog/inicio.html', {'mensaje': 'Categoría Guardada'})
    return render(request, 'blog/form_generico.html', {'form': form, 'titulo': 'Nueva Categoría'})
def agregar_post(request):
    form = PostForm(request.POST or None)
    if form.is_valid():
        Post.objects.create(**form.cleaned_data)
        return render(request, 'blog/inicio.html', {'mensaje': 'Post Guardado'})
    return render(request, 'blog/form_generico.html', {'form': form, 'titulo': 'Nuevo Post'})
def buscar_post(request):
    q = request.GET.get('titulo', '')
    res = Post.objects.filter(titulo__icontains=q) if q else []
    return render(request, 'blog/resultados.html', {'posts': res, 'query': q})
def lista_posts(request):
    # Esto busca todos los posts en tu base de datos
    posts = Post.objects.all()
    # Los manda al HTML que ya creaste en la carpeta blog
    return render(request, 'blog/lista_posts.html', {'posts': posts})