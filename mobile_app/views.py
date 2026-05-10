from django.shortcuts import render, redirect
from mobile_app.models import *
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required,user_passes_test
from django.contrib import messages
import random
from .models import OTPModel
from datetime import timedelta
from django.utils import timezone
from django.db.models import Q

# Create your views here.
def shop(request,category_id=None): #coz we have two urls for that view one with just product and another with category_id(None)
    categories = CategoryModels.objects.all()
    posts = PostModels.objects.filter(status=True)

    #category filter

    if category_id:
        posts = posts.filter(category_id=category_id) #don't need to write postmodel.filter coz we've written above

    # sorting
    sort = request.GET.get('sort')

    if sort == 'price_low':
        posts = posts.order_by('price')
    
    elif sort == 'price_high':
        posts = posts.order_by('-price')

    elif sort == 'latest':
        posts = posts.order_by('-created_at')

    context =  {"posts": posts, 'categories':categories,"category_id": category_id,}
    
    return render(request, "users/shop.html",context)


# ADMIN CHECK
def admin_only(user):
    return user.is_staff

@login_required
@user_passes_test(admin_only, login_url='login')
def product_list(request):
    posts = PostModels.objects.all()
    categories = CategoryModels.objects.all()
    return render(
        request,
        "dashboard/products_list.html",
        {"posts": posts, "category": categories},
    )



@login_required
@user_passes_test(admin_only, login_url='login')
def product_create(request):
    if request.method == "POST":
        posts = PostModels.objects.create(
            title=request.POST.get("title"),
            description=request.POST.get("description"),
            main_image=request.FILES.get("main_image"),
            image2=request.FILES.get("image2"),
            image3=request.FILES.get("image3"),
            image4=request.FILES.get("image4"),
            image5=request.FILES.get("image5"),
            price=request.POST.get("price"),
            category_id=request.POST.get("category"),
        )
        posts.save()
        return redirect("product_list")

@login_required
@user_passes_test(admin_only, login_url='login')
def product_update(request, pk):
    post = PostModels.objects.get(id=pk)
    if request.method == "POST":
        post.title = request.POST.get("title")
        post.description = request.POST.get("description")
        post.price = request.POST.get("price")

        #  REMOVE thumbnail images if needed
        #never want to remove main image, only replaced
        
        if request.POST.get('remove_image_2'):  
            post.image2.delete()
            post.image2 = None

        if request.POST.get('remove_image_3'):
            post.image3.delete()
            post.image3 = None

        if request.POST.get('remove_image_4'):
            post.image4.delete()
            post.image4 = None

        if request.POST.get('remove_image_5'):
            post.image5.delete()
            post.image5 = None

        #Replace images with new one

        #main_image
        if request.FILES.get("main_image"):
            post.main_image.delete()
            post.main_image = request.FILES.get("main_image")

        #image2
        if request.FILES.get('image2'):
            post.image2.delete()
            post.image2 = request.FILES.get('image2')

        #image3
        if request.FILES.get('image3'):
            post.image3.delete()
            post.image3 = request.FILES.get('image3')

        #image4
        if request.FILES.get('image4'):
            post.image4.delete()
            post.image4 = request.FILES.get('image4')

        #image5
        if request.FILES.get('image5'):
            post.image5.delete()
            post.image5 = request.FILES.get('image5')

        post.category_id = request.POST.get("category")
        post.save()
        return redirect("product_list")

@login_required
@user_passes_test(admin_only, login_url='login')
def product_delete(request, pk):
    post = PostModels.objects.get(id=pk)
    if request.method == "POST":
        post.delete()
        return redirect("product_list")
    


def Activate_Status(request, pk):
    post = PostModels.objects.get(id=pk)
    post.status = True
    post.save()
    return redirect("product_list")


def Deactivate_Status(request, pk):
    post = PostModels.objects.get(id=pk)
    post.status = False
    post.save()
    return redirect("product_list")


def category_list(request):
    categories = CategoryModels.objects.all()
    return render(request, "dashboard/category_list.html", {"category": categories})


def category_create(request):
    if request.method == "POST":
        Categories = CategoryModels.objects.create(
        name=request.POST.get("title"),
        image=request.FILES.get('image')
        )
        Categories.save()
        return redirect("category_list")


def category_update(request, pk):
    category = CategoryModels.objects.get(id=pk)
    if request.method == "POST":
        category.name = request.POST.get("title")
        if request.FILES.get("image"):
            category.image.delete()
            category.image = request.FILES.get("image")
        category.save()
        return redirect("category_list")


def category_delete(request, pk):
    category = CategoryModels.objects.get(id=pk)
    if request.method == "POST":
        category.delete()
        return redirect("category_list")


def Login(request):
    if request.method == "GET":
        return render(request, "users/login.html")

    if request.method == "POST":
        username_or_email = request.POST.get("username")
        password = request.POST.get("password")

        user_input = User.objects.filter(email=username_or_email).first()

        if user_input:
            username = user_input.username

        else:
            username = username_or_email

        if not username_or_email or not password:
            messages.error(request, "Please fill in all field!!")

        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, "Login successfully")
            return redirect("shop")

        else:
            messages.error(request, "Username or password is incorrect")
            return redirect("login")


def Logout(request):
    logout(request)
    return redirect("shop")


def register(request):
    if request.method == "GET":
        return render(request, "users/register.html")

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if not username or not email or not password:
            messages.error(request, "Please fill in all fields!!")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exist")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "email already exist")
            return redirect("register")

        if password != confirm_password:
            messages.error(request, "Password doesn't match!!")
            return redirect("register")

        user = User.objects.create_user(
            username=username, email=email, password=password
        )
        user.save()
        messages.success(request, "User register successful")
        return redirect("login")


def ChangePassword(request):
    user = request.user
    if request.method == "GET":
        return render(request,'users/changepassword.html')
    
    if request.method == "POST":
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_new_password = request.POST.get('confirm_new_password')

        if not user.check_password(old_password):
            messages.error(request,"Current password is incorrect!!")
            return redirect("ChangePassword")
        
        elif new_password != confirm_new_password:
            messages.error(request,'Password does not match')
            return redirect("ChangePassword")
        
        elif old_password == new_password:
            messages.error(request,"New password can't be the same as the old one")
            return redirect("ChangePassword")
        
        else:
            user.set_password(new_password)
            user.save()
            messages.success(request,"Password has been changed successfully")
            return redirect("login")
    

def EmailConfirmation(request):

    if request.method == "GET":
        return render(request, 'users/email_confirmation.html')

    if request.method == "POST":
        email = request.POST.get("email")

        #  Email not found
        if not User.objects.filter(email=email).exists():
            messages.error(request, "Email not found")
            return redirect("email_confirmation")

        #  Generate OTP
        code = str(random.randint(100000, 999999))

        #  Delete old OTPs
        OTPModel.objects.filter(email=email).delete()

        #  Create new OTP
        otp = OTPModel.objects.create(email=email, code=code)

        #  Send email 
        user = User.objects.get(email=email)
        user.email_user(
            subject="Your OTP Code",
            message=f"Your OTP is {code}"
        )

        # Redirect to OTP page with ID
        return redirect("otp_verify", otp_id=otp.id)

def OTPVerify(request, otp_id):
    otp_obj = get_object_or_404(OTPModel, id=otp_id)

    #  Expiry check (5 minutes)
    if timezone.now() > otp_obj.created_at + timedelta(minutes=5):
        otp_obj.delete()
        messages.error(request, "OTP expired. Try again.")
        return redirect("email_confirmation")

    if request.method == "POST":

        user_otp = (
            request.POST.get("otp1") +
            request.POST.get("otp2") +
            request.POST.get("otp3") +
            request.POST.get("otp4") +
            request.POST.get("otp5") +
            request.POST.get("otp6")
        )

        if user_otp == otp_obj.code:
            messages.success(request, "OTP verified successfully")

            
            return redirect("reset_password",otp_id=otp_id)   

        else:
            messages.error(request, "Invalid OTP")
            return redirect("otp_verify", otp_id=otp_id)

    return render(request, "users/otp.html", {"otp_id": otp_id})


def ResetPassword(request, otp_id):
    otp_obj = get_object_or_404(OTPModel, id=otp_id)

    if request.method == "POST":
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        # mismatch
        if new_password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("reset_password", otp_id=otp_id)

        # too short (basic validation)
        if len(new_password) < 6:
            messages.error(request, "Password must be at least 6 characters")
            return redirect("reset_password", otp_id=otp_id)

        #  get user
        user = User.objects.get(email=otp_obj.email)

        #  set new password
        user.set_password(new_password)
        user.save()

        #  delete OTP (important 🔥)
        otp_obj.delete()

        messages.success(request, "Password reset successful. Please login.")
        return redirect("login")

    return render(request, "users/reset_password.html")

@login_required
def add_to_cart(request, product_id):  # for adding product
    product = get_object_or_404(PostModels, id=product_id)

    # get cart if new user create a cart
    cart, created = Cart.objects.get_or_create(user=request.user)

    # add or update items inside the cart

    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)

    # if added a item to the cart is the first time
    if not created:
        cart_item.quantity += 1
    cart_item.save()

    return redirect("addtocart")


@login_required
def AddToCart_page(request):  # for showing cart page
    cart = Cart.objects.filter(user=request.user).first()
    items = cart.items.all() if cart else []
    total = sum(item.get_total() for item in items)
    context = {"cart": cart, "items": items, "total": total}

    return render(request, "users/addtocart.html", context)


def increase_quantity(request, pk):
    cart_item = get_object_or_404(CartItem, id=pk, cart__user=request.user)
    cart_item.quantity += 1
    cart_item.save()

    return redirect("addtocart")


def decrease_quantity(request, pk):
    cart_item = get_object_or_404(CartItem, id=pk, cart__user=request.user)

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()

    else:
        cart_item.delete()  # remove item if quantity not > 1

    return redirect("addtocart")


def product_detail(request,pk):
    product = get_object_or_404(PostModels,id=pk)
    return render(request,'users/product_detail.html',{'product':product})


def Search(request):
    query = request.GET.get("query", "")

    if query:
        posts = PostModels.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        ).order_by('-created_at')
    else:
        posts = PostModels.objects.all().order_by('-created_at')

    return render(request, 'users/shop.html', {
        "query": query,
        "posts": posts
    })