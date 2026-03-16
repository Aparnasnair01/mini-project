from django.shortcuts import render,HttpResponse,redirect
from .models import *
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth import authenticate
from django.core.files.storage import FileSystemStorage
from datetime import date,datetime,timedelta
from django.contrib.auth import logout
from django.http import JsonResponse
from .models import Feedback
from datetime import datetime
from django.utils.timezone import now 
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db.models import Min,Count,Sum,Max
from django.db.models import Q,F,aggregates,Func,Case, When,Exists, OuterRef, BooleanField
from django.db.models import Min,Count,Sum,ExpressionWrapper,IntegerField,FloatField,CharField,ExpressionList, Subquery
# Create your views here.
today = date.today()





def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def services(request):
    data=CleaningPackage.objects.all()
    return render(request, 'services.html',{"data":data})
def user_login(request):
    return render(request,'login.html')
def user_registration(request):
    return render(request,'user_registration.html')

def login_action(request):
    u=request.POST.get("username")
    p=request.POST.get("password")
    obj=authenticate(username=u,password=p)
    if obj is not None:
        if obj.is_superuser == 1:
            request.session['aname'] = u
            request.session['slogid'] = obj.id
            return redirect('admin_home')
        else:
          messages.add_message(request, messages.INFO, 'Invalid User.')
          return redirect('user_login')
    else:
        newp=p
        try:
            obj1=Login.objects.get(username=u,password=newp)

            if obj1.Usertype=="User":
                if(obj1.status=="Approved"):
                    request.session['uname'] = u
                    request.session['slogid'] = obj1.login_id
                    return redirect('user_home')
                elif(obj1.status=="Not Approved"):
                  messages.add_message(request, messages.INFO, 'Waiting For Approval.')
                  return redirect('user_login')
                else:
                  messages.add_message(request, messages.INFO, 'Invalid User.')
                  return redirect('user_login')
                
            elif obj1.Usertype=="Worker":
                if(obj1.status=="Approved"):
                    request.session['wname'] = u
                    request.session['wlogid'] = obj1.login_id
                    return redirect('worker_home')
                elif(obj1.status=="Not Approved"):
                  messages.add_message(request, messages.INFO, 'Waiting For Approval.')
                  return redirect('user_login')
                else:
                  messages.add_message(request, messages.INFO, 'Invalid User.')
                  return redirect('user_login')
            else:
                 messages.add_message(request, messages.INFO, 'Invalid User.')
                 return redirect('user_login')
        except Login.DoesNotExist:
         messages.add_message(request, messages.INFO, 'Invalid User.')
         return redirect('user_login') 
        
def user_action(request):
   
    username=request.POST.get("username")
    data = {
       'username_exists':      Login.objects.filter(username=username).exists(),
        'error':"Username Already Exist"
    }
    if(data["username_exists"]==False):
        tbl1=Login()
        username=request.POST.get("username")
        tbl1.username=request.POST.get("username")
        password=request.POST.get("password")
        tbl1.password=password
        tbl1.Usertype="User"
        tbl1.status="Approved"
        tbl1.save()
        obj=Login.objects.get(username=username,password=password)

        u=UserRegister()

        u.login_id = obj.login_id
        u.Name=request.POST.get("Name")
        u.phone_number =request.POST.get("phone")
        u.Email=request.POST.get("Email")
        u.Address=request.POST.get("Address")
        u.save()
        messages.add_message(request, messages.INFO, 'Registered successfully.')
        return redirect('user_registration')
    else:
        messages.add_message(request, messages.INFO, 'User name is already Exist. Sorry Registration Failed.')
        return redirect('user_registration')


def worker_reg(request):
    return render(request,'master/worker_registration.html')


def worker_action(request):
    username = request.POST.get("username")
    data = {
        'username_exists': Login.objects.filter(username=username).exists(),
        'error': "Username Already Exists"
    }
    
    if not data["username_exists"]:
       
        tbl1 = Login()
        tbl1.username = username
        tbl1.password = request.POST.get("password")
        tbl1.Usertype = "Worker"
        tbl1.status = "Approved"
        tbl1.save()
        
        
        obj = Login.objects.get(username=username, password=tbl1.password)
        
        
        w = WorkerRegister()
        w.login = obj
        w.Name = request.POST.get("Name")
        w.phone_number = request.POST.get("phone")
        w.Email = request.POST.get("Email")
        w.Address = request.POST.get("Address")
        w.save()
        
        messages.add_message(request, messages.INFO, 'Worker registered successfully.')
        return redirect('worker_reg')
    else:
        messages.add_message(request, messages.INFO, 'Username already exists. Sorry, registration failed.')
        return redirect('worker_reg')


   

    
def admin_logout(request):
    logout(request)
    request.session.delete()
    return redirect('user_login')

def wo_logout(request):
    logout(request)
    request.session.delete()
    return redirect('user_login')

def user_logout(request):
    logout(request)
    request.session.delete()
    return redirect('user_login')


def admin_home(request):
    if 'aname' in request.session:
     return render(request,'Master/index.html')
    else:
      return redirect('user_login')
    
def worker_home(request):
    if 'wname' in request.session:
     data=WorkerRegister.objects.get(login_id= request.session['wlogid'])
     request.session['worker_id']=data.w_id
     return render(request,'Worker/index.html')
    else:
      return redirect('user_login')
    
    
def user_list(request):
    if 'aname' in request.session:
     data=UserRegister.objects.all()
     return render(request,'Master/user_list.html',{'data':data})
    else:
      return redirect('user_login')        
def user_home(request):
    if 'uname' in request.session:
     data=UserRegister.objects.get(login_id= request.session['slogid'])
     request.session['user_id']=data.user_id
     return render(request,'User/index.html')
    else:
      return redirect('user_login')    
    
def user_profile(request):
    if 'uname' in request.session:
     log_id=request.session['slogid']
     data=UserRegister.objects.get(login_id=log_id)
     return render(request,'User/user_profile.html',{'data':data})
    else:
      return redirect('user_login')  
    
def profile(request):
    if 'uname' not in request.session:
        return redirect('user_login')

    if request.method == 'POST':
        try:
            obj = UserRegister.objects.get(user_id=request.POST.get("user"))
            obj.Name = request.POST.get("Name")
            obj.Email = request.POST.get("Email")
            obj.phone_number = request.POST.get("phone_number")
            obj.Address = request.POST.get("Address")
            obj.save()
            messages.success(request, 'Updated successfully..')
            return redirect('user_profile')
        except UserRegister.DoesNotExist:
            messages.error(request, 'User not found')
            return redirect('user_profile')

    data = UserRegister.objects.get(user_id=request.session['user_id'])
    return render(request, 'user/user_profile.html', {"data": data})


def worker_profile(request):
    if 'wname' in request.session:
     log_id=request.session['wlogid']
     data=WorkerRegister.objects.get(login_id=log_id)
     return render(request,'worker/worker_profile.html',{'data':data})
    else:
      return redirect('user_login')  
    

def w_profile(request):
    if 'wname' not in request.session:
        return redirect('user_login')

    if request.method == 'POST':
        try:
            obj = WorkerRegister.objects.get(w_id=request.POST.get("worker"))
            obj.Name = request.POST.get("Name")
            obj.Email = request.POST.get("Email")
            obj.phone_number = request.POST.get("phone_number")
            obj.Address = request.POST.get("Address")
            obj.save()
            messages.success(request, 'Updated successfully..')
            return redirect('worker_profile')
        except WorkerRegister.DoesNotExist:
            messages.error(request, 'User not found')
            return redirect('worker_profile')

    data = WorkerRegister.objects.get(w_id=request.session['w_id'])
    return render(request, 'worker/worker_profile.html', {"data": data})


def feedback_view(request):
    if 'uname' in request.session:
        username = request.session['uname']
        try:
            user =UserRegister.objects.get(login_id= request.session['slogid'])
        except UserRegister.DoesNotExist:
            messages.error(request, 'User not found')
            return redirect('/user_home')

        if request.method == 'POST':
            feedback_text = request.POST.get("feedback")
            if feedback_text:
                # Create a Feedback object
                obj = Feedback()
                obj.feedback = feedback_text
                obj.date = now() 
                obj.user = user 
                obj.save()
                messages.success(request, 'Submitted successfully')
            else:
                messages.error(request, 'Feedback cannot be empty')
            return redirect('feedback_view')
        else:
            data = Feedback.objects.filter(user=user)
            return render(request, 'user/feedback.html', {'data': data})
    elif 'aname' in request.session:
        data = Feedback.objects.all()
        return render(request, 'master/feedback.html', {'data': data})
    else:
        return redirect('user_home')
    

def reply(request):
    if 'aname' in request.session:
        if request.method == 'POST':
            fd_id = request.POST['fd_id']
            reply = request.POST['reply']
            Feedback.objects.filter(fd_id=fd_id).update(reply=reply)
            messages.success(request, 'Submitted successfully')
            return redirect('feedback_view')
        else:
            return redirect('feedback_view')
    else:
        return redirect('user_home')


def worker_list(request):
    if 'aname' in request.session:
        data = WorkerRegister.objects.all()
        return render(request, 'Master/worker_list.html', {"data": data})
    else:
      return redirect('user_login')
    
def delete_worker(request):
   if 'aname' in request.session:
         if "login_id" in request.GET:
            try:
                obj=Login.objects.get(login_id=request.GET.get("login_id"))
                obj.delete()
                messages.success(request,'deleted successfull')
                return redirect('worker_list')
            except Exception:
                return redirect('worker_list')
         else:
                return redirect('worker_list')
   else:
      return redirect('user_login')
    
def package(request):
    if 'aname' in request.session:
        
        return render(request, 'Master/add_package.html')
    else:
      return redirect('user_login')


    

def add_package(request):
    if 'aname' not in request.session:
        return redirect('user_login')

    if request.method == 'POST':
        obj = CleaningPackage()
        obj.name = request.POST.get("name")
        obj.description = request.POST.get("description")
        obj.price = request.POST.get("price")
        obj.save()
        messages.success(request, 'Added successfully')
        return redirect('package')

    return render(request, 'master/add_package.html')



def list_package(request):
    data=CleaningPackage.objects.all()
    return render(request,'master/list_package.html',{"data":data})  


def delete_package(request):
   if 'aname' in request.session:
         if "c_id" in request.GET:
            try:
                obj=CleaningPackage.objects.get(c_id=request.GET.get("c_id"))
                obj.delete()
                return redirect('list_package')
            except Exception:
                return redirect('list_package')
         else:
                return redirect('list_package')
   else:
      return redirect('user_login')
   
def edit_package(request):
    if 'aname' in request.session:
     c_id=request.session['slogid']
     data=CleaningPackage.objects.get(c_id=request.GET.get("c_id"))
     return render(request,'Master/edit_package.html',{'data':data})
    else:
      return redirect('user_login')  
    
def update_package(request):
    if 'aname' not in request.session:
        return redirect('user_login')

    if request.method == 'POST':
        try:
            obj = CleaningPackage.objects.get(c_id=request.POST.get("package"))
            obj.name = request.POST.get("name")
            obj.description = request.POST.get("description")
            obj.price = request.POST.get("price")
            obj.save()
            messages.success(request, 'Updated successfully..')
            return redirect('list_package')
        except CleaningPackage.DoesNotExist:
            messages.error(request, 'User not found')
            return redirect('list_package')

    data = CleaningPackage.objects.get(c_id=request.session['c_id'])
    return render(request, 'Master/list_package.html', {"data": data})


def package_list(request):
    if 'uname' in request.session:
        data=CleaningPackage.objects.all()
        return render(request, 'user/package_list.html',{"data":data})
    else:
        return redirect('user_login')
    


def book_package(request):
    if 'uname' not in request.session:
        return redirect('user_login')

    if request.method == 'POST':
        package_id = request.POST.get('c_id')
        service_date = request.POST.get('service_date')
        amount = request.POST.get('amount')


        if Booking.objects.filter(package_id=package_id, service_date=service_date).exists():
            messages.error(request, 'This package is already booked for the selected date.')
            return redirect('package_list')

        obj = Booking()
        obj.package_id = package_id
        obj.service_date = service_date
        obj.amount = amount
        obj.booking_date = date.today()
        obj.user_id = request.session['user_id']
        obj.save()

        messages.success(request, 'Booked successfully')
        return redirect('package_list')

    else:
        return render(request, 'User/book_package.html')

        

def bookpackage_show(request):
    if 'uname' in request.session:
        c_id=request.session['slogid']
        data=CleaningPackage.objects.get(c_id=request.GET.get("c_id"))
        return render(request,'User/book_package.html',{'data':data})
    else:
      return redirect('user_login')  



def bookings(request):
    if 'aname' in request.session:
        data = Booking.objects.annotate(
        has_workassign=Case(
        When(
            Exists(WorkAssign.objects.filter(booking=OuterRef('b_id'))),
            then=True
        ),
        default=False,
        output_field=BooleanField()
              ))
        data1 = WorkerRegister.objects.all()
        return render(request, 'Master/bookings.html', {'data': data, 'data1': data1 })
    else:
        return redirect('user_login')
    

def assign_worker(request):
    if 'aname' not in request.session:
        return redirect('user_login')

    if request.method == 'POST':
        worker_id = request.POST.get('worker')
        booking_id = request.POST.get('b_id')

        existing_assignment = WorkAssign.objects.filter(worker_id=worker_id, booking_id=booking_id).exists()

        if existing_assignment:
            messages.error(request, "Worker is already assigned..!")
            return redirect('bookings')

        obj = WorkAssign()  
        obj.status = 'Assigned'
        obj.booking_id = booking_id  
        obj.worker_id = worker_id 
        obj.save()
        messages.success(request, "Worker assigned successfully.")
        return redirect('bookings')

    return render(request, 'Master/bookings.html')




def status(request):
    if 'wname' in request.session:
        if request.method == 'POST':
            wa_id = request.POST.get('wa_id')  
            new_status = request.POST.get('status')
            
            work_assign = WorkAssign.objects.filter(wa_id=wa_id).first()
            if work_assign:
                work_assign.status = new_status
                work_assign.save()
                
                if work_assign.booking:  # Ensure there is a related booking
                    booking = work_assign.booking
                    booking.status = new_status
                    booking.save()
                
                messages.success(request, 'Submitted successfully')
            else:
                messages.error(request, 'Work Assignment not found')
                
            return redirect('work_list')
        else:
            return redirect('work_list')
    else:
        return redirect('user_login')


    

def my_bookings(request):
    if 'uname' in request.session:
        username = request.session['uname']
        user =UserRegister.objects.get(login_id= request.session['slogid'])
        data = Booking.objects.filter(user=user)
        return render(request, 'user/my_bookings.html', {'data': data})
    else:
        return redirect('user_login')
    

def work_list(request):
    if 'wname' in request.session:
        workername = request.session['wname']
        worker =WorkerRegister.objects.get(login_id= request.session['wlogid'])
        data = WorkAssign.objects.filter(worker=worker).exclude(status='completed')
        return render(request, 'worker/work_list.html', {'data': data})
    else:
        return redirect('user_login')
    
def completed(request):
    if 'wname' in request.session:
        workername = request.session['wname']
        worker =WorkerRegister.objects.get(login_id= request.session['wlogid'])
        data = WorkAssign.objects.filter(worker=worker, status='completed')
        return render(request, 'worker/completed.html', {'data': data})
    else:
        return redirect('user_login')
    



def completed_work(request):
    if 'aname' not in request.session:
        return redirect('user_login')

    c_work = WorkAssign.objects.filter(status="completed").select_related('booking','worker')
    return render(request,  'Master/c_works.html', {'c_work': c_work})




