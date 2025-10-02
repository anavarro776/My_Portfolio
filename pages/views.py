from django.shortcuts import render
from  .forms import ContactForm
from django.core.mail import send_mail

# Create your views here.
def home_view (request):
    return render(request,'pages/home.html')

def projects_view(request):
    return render(request, 'pages/projects.html')

def contact_view(request):
    if request.method == 'POST':
        form=ContactForm(request.POST)
        
        if form.is_valid():
            name=form.cleaned_data['name']
            email=form.cleaned_data['email']
            message=form.cleaned_data['message']

            message_body=( 
                f'You have a new email from Portfolio\n'
                f'Name:{name}\n'
                f'Email:{email}\n'
                f'Message: {message}\n'
            )

            try:
                send_mail(
                    "Email from protfolio",
                    message_body,
                    email,
                    ['anavarro776@gmail.com']
                 )
                
                form=ContactForm()
                return render(request, 'pages/contact.html',{'form':form})
            except Exception as e:
                print (f'Error sending email:{e}')

                return render(request, 'pages/contact.html',{'form':form})

                

                



              
        else :
            print('data'+name,email,message)


    else:
        form=ContactForm()
        return render(request,'pages/contact.html',{'form':form})

    form=ContactForm()
    return render(request, 'pages/contact.html',{'form':form})

def experience_view(request):
    return render(request, 'pages/experience.html')

