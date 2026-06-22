from django.shortcuts import render ,redirect
from django.contrib import messages
from .models import Current_Balance,TrackingHistory,RequestLogs
# Create your views here.
def index(request):
    
    if request.method=='POST':
        
        description=request.POST.get('description')
        amount=request.POST.get('amount')
        current_balance,_= Current_Balance.objects.get_or_create(id=1)
        expense_type='CREDIT'
        
        if float(amount)<0:
            expense_type="DEBIT"
        elif float(amount)==0:
            messages.error(request,"enter wrong amount please enter >0 or <0")
            redirect('/')
            
        trackinghistory=TrackingHistory.objects.create(amount=amount,description=description,expense_type=expense_type,current_balance=current_balance)
        
        current_balance.current_balance+=float(trackinghistory.amount)
        current_balance.save()
        print(description,amount)
        
        redirect('/')
    
    current_balance,_=Current_Balance.objects.get_or_create(id=1)
    income=0
    expense=0
    for tracking_history in TrackingHistory.objects.all():
         
        if tracking_history.expense_type=='CREDIT':
             income+=tracking_history.amount
             print(income)
        else:
            expense+=tracking_history.amount
            print(expense)
    context={
        'current_balance':current_balance,
        'income':income,
        'expense':expense,
        'transactions':TrackingHistory.objects.all()
    }
    
    return render(request,'index.html',context)
    #return render(request,'index.html')
