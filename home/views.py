from django.shortcuts import redirect, render
from .forms import SignUpForm

def homeview(request):
    return render(request,'home/index.html')

def contact(request):
    return render(request,'home/contact.html')

def about(request):
    return render(request,'home/about.html')

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login/')
    else:
        form = SignUpForm()
    
    return render(request,'home/signup.html/',{'form':form})
        

    

