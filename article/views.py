from django.shortcuts import render, get_object_or_404,redirect
from .models import Article
from .form import ArticleForm, UserForm
from django.http import Http404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages





def liste_articles(request,*args, **kwargs):
    articles = Article.objects.all()   
    context = {
        'articles':articles
    }

    return render(request, 'store/liste_article.html', context )

#creation d'un article
@login_required
def Articlecreate(request):
    form = ArticleForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        form = ArticleForm()
        messages.success(request,"l'article a ete cree avec succes")
        return redirect('liste_articles')
    return render(request, 'store/create.html', {'form':form, 'message':messages})

@login_required
def modifier(request, my_id):
    messages =""
    obj = get_object_or_404(Article,id=my_id)
    form = ArticleForm(request.POST or None, instance =obj)
    if form.is_valid():
       form.save()
       form = ArticleForm()
       messages = 'les modifications ont ete faite avec succes'
    return render(request, 'store/update.html', {'form':form, 'message': messages})

@login_required
def table(request):
    obj= Article.objects.all()
    return render(request, 'store/table.html', {'obj':obj})

@login_required
def deleteArticle(request, my_id):
    obj = get_object_or_404(Article, id=my_id) 
    name = obj.name
    if request.method=='POST':
        obj.delete()
        return redirect('table')

    return render(request, "store/delete.html", {'name':name})

@login_required
def detail_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    context = {
        'article': article
    }
    return render(request, 'store/detail_article.html', context)

def register(request):
    form = UserForm()
    if request.method=='POST':
        form = UserForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'votre compte a ete cree avec succes')
            return redirect('login')
        else:
            messages.error(request, form.errors)
    return render(request, 'store/register.html', {'form':form})


def connexion(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_active:
            login(request, user)
            messages.success(request, 'Welcome')
            return redirect('table')
        else:
           messages.error(request, 'username or password incorrect')
    return render(request, 'store/login.html')

@login_required
def deconnected(request):
    logout(request)
    return redirect('login')
    