from django.http import HttpResponse
from django.shortcuts import render,redirect,get_object_or_404
from product.models import Product,Contactus,Signup,Slider
from application.models import ApplyApplication

def homepage(request):
   
    title = {'title': 'Apporva | Home'}
    return render(request,'index.html',title)

def productdata(request):
    products = Product.objects.all()
    
    context = {'products': products,
               'page_title':'Apporva | Product'
             }
    return render(request,'shop.html',context)


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    #print(product.query)
    return render(request, 'product-details.html', {
        'product': product
    })

def Contact(request):

    title = {'title': 'Apporva | Contact'}
    return render(request,'contact.html',title)


def Shopingcart(request):

    title = {'title': 'Apporva | Shopingcart'}
    return render(request,'shoping-cart.html',title)

def Blog(request):

    title = {'title': 'Apporva | Blog'}
    return render(request,'blog.html',title)

def About(request):

    title = {'title': 'Apporva | About'}
    return render(request,'about.html',title)

def SignIn(request):

    title = {'title': 'Apporva | SignIn'}
    return render(request,'signin.html',title)



def sendData(request):
   
    if request.method == "POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        contact=Contactus(name=name,email=email,phoneno=phone,subject=subject,message=message)
        contact.save()
    return redirect('/contact')




def SignUp(request):
    if request.method == "POST":
        Signup.objects.create(
            fullname=request.POST.get("fullname"),
            fathername=request.POST.get("fathername"),
            email=request.POST.get("email"),
            mobile=request.POST.get("mobile"),
            dob=request.POST.get("dob"),
            mothername=request.POST.get("mothername"),
            gender=request.POST.get("gender"),
            address=request.POST.get("address"),
            password=request.POST.get("password"),
        )
        return redirect('/signup')

    title = {'title': 'Apporva | SignUp'}
    return render(request, "signup.html", title)




def applicationData(request):
    title = {'title': 'Apporva | Application'}

    if request.method == "POST":

        fullname = request.POST.get("fullname")
        address = request.POST.get("address")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        school = request.POST.get("school")
        degree = request.POST.get("degree")
        year = request.POST.get("year")
        company = request.POST.get("company")
        position = request.POST.get("position")
        dates = request.POST.get("dates")
        skills = request.POST.get("skills")
        reference = request.POST.get("reference")
        relationship = request.POST.get("relationship")
        referencephone = request.POST.get("referencephone")
        signature = request.POST.get("signature")

        # Validation

        if fullname == "":
            return render(request, "application.html",
                          {"title": "Apporva | Application",
                           "error": "Full Name is required"})

        if len(phone) != 10:
            return render(request, "application.html",
                          {"title": "Apporva | Application",
                           "error": "Phone Number must be 10 digits"})

        if ApplyApplication.objects.filter(email=email).exists():
            return render(request, "application.html",
                          {"title": "Apporva | Application",
                           "error": "Email already exists"})

        ApplyApplication.objects.create(
            full_name=fullname,
            address=address,
            phone=phone,
            email=email,
            school=school,
            degree=degree,
            year_completed=year,
            company_name=company,
            position=position,
            employment_dates=dates,
            skills=skills,
            reference_name=reference,
            relationship=relationship,
            reference_phone=referencephone,
            signature=signature,
        )

        return render(request, "application.html",
                      {"title": "Apporva | Application",
                       "success": "Application Submitted Successfully"})

    return render(request, "application.html", title)
   


