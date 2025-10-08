from django.shortcuts import render, get_object_or_404,redirect
from .models import Article
from .form import ArticleForm
from django.http import Http404




def liste_articles(request,*args, **kwargs):
    articles = Article.objects.all()   
    context = {
        'articles':articles
    }

    return render(request, 'store/liste_article.html', context )

#creation d'un article
def Articlecreate(request):
    message=''
    form = ArticleForm(request.POST or None)
    if form.is_valid():
        form.save()
        form = ArticleForm()

        message="l'article a ete cree avec succes"
    return render(request, 'store/create.html', {'form':form, 'message':message})

def modifier(request, my_id):
    messages =""
    obj = get_object_or_404(Article,id=my_id)
    form = ArticleForm(request.POST or None, instance =obj)
    if form.is_valid():
       form.save()
       form = ArticleForm()
       messages = 'les modifications ont ete faite avec succes'
    return render(request, 'store/update.html', {'form':form, 'message': messages})

def table(request):
    obj= Article.objects.all()
    return render(request, 'store/table.html', {'obj':obj})

def deleteArticle(request, my_id):
    obj = get_object_or_404(Article, id=my_id) 
    name = obj.name
    if request.method=='POST':
        obj.delete()
        return redirect(table)

    return render(request, "store/delete.html", {'name':name})

def detail_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    context = {
        'article': article
    }
    return render(request, 'store/detail_article.html', context)
