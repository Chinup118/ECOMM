from django.shortcuts import render, HttpResponse, redirect
from django.views import View
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Product
from django.db.models import Q

# Create your views here.

def about(request):
    return HttpResponse("This is About page")

# def home(request):
#     return HttpResponse("This is index page")

def edit(request, rid):
    print("ID to be edited", rid)
    print(type(rid))
    return HttpResponse("ID  to be edit "+rid)

def addition(request, x1, x2):
    a=int (x1) + int (x2)
    print("Addition is: ", a)
    return HttpResponse("Addition is "+ str(a))

class  SimpleView(View):
    def get(self, request):
        return HttpResponse("Hello this is class based views")
    
def hello(request):
    context={}
    context['greet']='Hey! We are learning Django Template Language (DTL)'
    context['x']=20
    context['y']=200
    context['l']=['10, 20, 30, 40, 50']
    context['products']=[
        {'id':1, 'name':'samsung', 'cat':'mobile', 'price':2000 },
        {'id':2, 'name':'jeans', 'cat':'clothes', 'price':750 },
        {'id':3, 'name':'woodland', 'cat':'shoes', 'price':4500 },
        {'id':4, 'name':'Tshirt', 'cat':'clothes', 'price':450 },
        {'id':2, 'name':'jeans', 'cat':'clothes', 'price':750 },
        {'id':3, 'name':'woodland', 'cat':'shoes', 'price':4500 },
        {'id':4, 'name':'Tshirt', 'cat':'clothes', 'price':450 },
    ]
    return render(request,'hello.html', context)

# ----------------------ecomm starts -------------------------------
def index(request):
    # userid=request.user.id
    # print("ID of logged in user", userid)
    # print(request.user.is_authenticated)
    context={}
    p=Product.objects.filter(is_active=True)
    context['product']=p
    # print(p)
    return render(request, 'index.html', context)

def product_details(request, pid):
    p=Product.objects.filter(id=pid)
    print(p)
    context={}
    context['products']=p
    return render(request, 'product_details.html', context)

def register(request):
    if request.method=='POST':
        uname=request.POST['uname']
        upass=request.POST['upass']
        ucpass=request.POST['ucpass']
        context={}
        if uname=="" or upass=="" or ucpass=="":
            context['errormsg']="Fields cannot be empty"
        elif upass!=ucpass:
            context['errormsg']="Password and Confirm Password didn't match!"
        else:
            try:
                u=User.objects.create(password=upass, username=uname, email=uname)
                u.set_password(upass)
                u.save()
                context['success']='User Created Successfully'
            except Exception:
                context['errormsg']='User with same username already exists!!'
        return render(request, 'register.html', context)
            # return HttpResponse('user created')
    else:
        return render(request, 'register.html')


def user_login(request):
    if request.method=='POST':
        uname=request.POST['uname']
        upass=request.POST['upass']
        # print(uname, '-', upass)
        context={}
        if uname=="" or upass=="":
            context['errormsg']='Fields cannot be empty'
            return render(request, 'login.html', context)
        else:
            u=authenticate(username=uname, password=upass)
            print(u)
            if u is not None:
                login(request, u)
                return redirect('/') 
            else:
                context['errormsg']="Invalid Username and Password!!"
                return render(request, 'login.html', context)
        # return render(request, 'login.html', context)
    else:
        return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('/')

def catfilter(request,cv):
    q1=Q(is_active=True)
    q2=Q(cat=cv)
    p=Product.objects.filter(q1 & q2)
    print(p)
    context={}
    context['product']=p
    return render(request, 'index.html', context)

def sort(request, sv):
    if sv=='0':
        #ascending order
        col='price'
    else:
        #descending value
        col='-price'
    p=Product.objects.filter(is_active=True).order_by(col)
    context={}
    context['product']=p
    return render(request, 'index.html', context)

def range(request):
    min=request.GET['min']
    max=request.GET['max']
    q1=Q(is_active=True)
    q2=Q(price__gte=min)
    q3=Q(price__lte=max)
    p=Product.objects.filter(q1 & q2 & q3)
    context={}
    context['product']=p
    return render(request, 'index.html', context) 