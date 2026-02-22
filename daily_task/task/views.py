from urllib import request
from django.shortcuts import render,redirect,HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .models import Task

def signup(request):

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password1")
        Confirm_password = request.POST.get("password2")
        
        if password != Confirm_password:
            return HttpResponse("Your password is not matching")
        if User.objects.filter(username=username).exists(): 
            return HttpResponse("Username already exists")
        else:
            Users = User.objects.create_user(username=username, email=email, password=password)
            Users.save()
            
        return redirect('loginpage')  
    return render(request, 'signup.html')

def loginpage(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
      
        user = authenticate(request,username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('task')
        else:
            return HttpResponse("Invalid username or password")
        

    return render(request, 'loginpage.html')

def task(request):
    if not request.user.is_authenticated:
        return redirect('loginpage')
    
    if request.method == "POST":
        task_title = request.POST.get("task")
        Task.objects.create(
            title=task_title,
            user=request.user
        )
        return redirect('task')
    
   
    res = Task.objects.filter(user=request.user)

    return render(request, 'task.html', {"res": res})

def delete_task(request,task_srno):
        Task.objects.filter(srno=task_srno, user=request.user).delete()
        return redirect('task')

def logout(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('loginpage')