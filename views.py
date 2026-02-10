
from django.shortcuts import render , redirect
from .forms import SignupForm
from django.contrib.auth import authenticate, login,logout
from django.http import HttpResponseRedirect


# Create your views here.
def index(request):
    return render(request , 'index.html')

def signup(request):
    if request.method=='POST':
      form =  SignupForm(request.POST)
      if form.is_valid():
         form.save()
         return redirect('index')

    else:
        form=SignupForm()
        
    return render(request ,'signup.html' , {'form':form})



from django.views.decorators.csrf import csrf_protect
@csrf_protect
def signin(request):
    if request.method == 'POST':
      username = request.POST.get("username")
      password = request.POST.get('pass') 

      user = authenticate(request , username=username , password=password)

      if user is not None:
         login(request ,user)
         return redirect('index')
      else:
         return render(request ,'login.html',{
            'error':'invalid credentials'
         })
    return render(request , 'login.html')

# =========================================================LOGOUT 
def logout_view(request):
   logout(request)
   return render(request , 'login.html', {
      'message':"you have been logged out."
   })


# ============================= item listings 

items =['Phones','Laptops','Wallets','Games']
def list_items(request):
   return render(request , 'listing.html',{
      'items':items
   })



# ================================= itms details 
def item_details(request , item_name):
   if item_name not in items:
      return HttpResponseRedirect('items not found' , status=404)
   return render(request , 'items.html',{
      'item':item_name
   })