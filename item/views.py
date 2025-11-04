from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from item.forms import EditItemForm, NewItemForm
from .models import Item
from django.db.models import Q

def item(request):
    items = Item.objects.filter(is_sold=False)
    return render(request,'item/item.html',{'items':items})

def detail(request,pk):
    item = get_object_or_404(Item,pk=pk)
    related_items = Item.objects.filter(category=item.category,is_sold=False).exclude(pk=pk)[0:3]
    query = request.GET.get('query','')
    category_id = request.GET.get('category', 0)
    
    if query:
        item = item.filter(Q(name__icontains=query)|Q(description__icontains=query))

    if category_id:
        item = item.filter(category_id=category_id)    


    return render(request,'item/detail.html',
                  {'item':item,
                   'related_items':related_items,
                   'query':query,
                   'category_id':int(category_id),
                   })
@login_required
def edit(request,pk):
    item = get_object_or_404(Item,pk=pk,owner=request.user)
    if request.method == 'POST':
        form = EditItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            item = form.save()
            return redirect('item:detail',pk=item.id)
    else:
        form = EditItemForm(instance=item)
    return render(request,'item/form.html',{
        'form':form,
        'title':'Edited title'
    })    



@login_required
def delete(request,pk):
    item = get_object_or_404(Item,pk=pk,owner=request.user)
    item.delete()

    return redirect('item:items')
    


@login_required
def new(request):
    if request.method == 'POST':
        form = NewItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.owner = request.user
            item.save()
            return redirect('item:detail',pk=item.id)
    else:
        form = NewItemForm()

    return render(request,'item/form.html',
                  {
                    'form':form,
                    'title':'New Item'
                                            
                })    


        
        






