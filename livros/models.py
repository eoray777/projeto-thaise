from django.db import models

class Livro(models.Model):
    titulo        = models.CharField(max_length=200)
    autor         = models.CharField(max_length=150)
    editora       = models.CharField(max_length=150)
    ano           = models.IntegerField()
    paginas       = models.IntegerField()
    categoria     = models.CharField(max_length=80)
    isbn          = models.CharField(max_length=20)
    idioma        = models.CharField(max_length=50)
    descricao     = models.TextField()
    cadastrado_por = models.CharField(max_length=100)

    def __str__(self):
        return self.titulo   # mostra o título no painel admin
