from django.shortcuts import render, redirect, get_object_or_404
from .models import Livro

def home(request):
    return render(request, 'livros/home.html')

def cadastrar(request):
    if request.method == 'POST':
        livro = Livro(
            titulo=request.POST['titulo'],
            autor=request.POST['autor'],
            editora=request.POST['editora'],
            ano=request.POST['ano'],
            paginas=request.POST['paginas'],
            categoria=request.POST['categoria'],
            isbn=request.POST['isbn'],
            idioma=request.POST['idioma'],
            descricao=request.POST['descricao'],
            cadastrado_por=request.POST['cadastrado_por']
        )
        livro.save()
        return redirect('confirmacao')
    return render(request, 'livros/cadastrar.html')
def listar(request):
    livros = Livro.objects.all()
    return render(request, 'livros/listar.html',
                  {'livros': livros})

def consultar(request):
    resultado = None
    if request.method == 'POST':
        nome = request.POST['titulo']
        resultado = Livro.objects.filter(
            titulo__icontains=nome)
    return render(request, 'livros/consultar.html',
                  {'resultado': resultado})

def deletar(request, id):
    livro = get_object_or_404(Livro, id=id)
    livro.delete()
    return redirect('listar')

def detalhes(request, id):
    livro = get_object_or_404(Livro, id=id)
    return render(request, 'livros/detalhes.html',
                  {'livro': livro})
def sobre(request):
    return render(request, 'livros/sobre.html')
def contato(request):
    return render(request, 'livros/contato.html')
def confirmacao(request):
    return render(request, 'livros/confirmacao.html')