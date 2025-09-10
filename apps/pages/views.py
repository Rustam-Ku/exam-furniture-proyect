from django.shortcuts import render
from apps.pages.models import ContactModel,Newsletter,Users_Register,ProductCategory,ProductCatalog,ProductColor,ProductModel
# Create your views here.
def custom_404(request, exception=None):
    return render(request, "404.html", status=404)

def about(request):
    return render(request, "about-us.html")

def blog_detail(request):
    return render(request, "blog-detail.html")

def blog_list_left(request):
    return render(request, "blog-list-sidebar-left.html")

def contact(request):
    if request.method == "POST":
        data = request.POST
        validated_data = {
            "full_name" : data.get("full_name"),
            "email" : data.get("email"),
            "subject" : data.get("subject"),
            "message" : data.get("message")
        }
        ContactModel.objects.create(**validated_data)
        return render(request, "contact.html")
    else:
        return render(request, "contact.html")

def home3(request):
    if request.method == "POST":
        email = request.POST.get("email")
        obj, created = Newsletter.objects.get_or_create(email=email)
        
        obj.subscription_count += 1
        obj.save()
        return render(request, "home3.html")
    else:
        return render(request, "home3.html")

def product_cart(request):
    return render(request, "product-cart.html")

def product_checkout(request):
    return render(request, "product-checkout.html")

def product_detail(request):
    return render(request, "product-detail.html")

def product_grid_left(request):
    categories = ProductCategory.objects.all()
    manufactures = ProductCatalog.objects.filter(type=ProductCatalog.MANUFACTURE)
    category = ProductCatalog.objects.filter(type=ProductCatalog.CATEGORY)
    colors = ProductColor.objects.all()
    products = ProductModel.objects.all()

    cat_id = request.GET.get('cat')
    color_id = request.GET.get('color')
    category_id = request.GET.get('category')
    manufacture_id = request.GET.get('manufacture')
    q = request.GET.get('q')

    if cat_id:
        products.filter(categories=cat_id)
    if color_id:
        products.filter(categories=color_id)
    if category_id:
        products.filter(categories=category_id)
    if manufacture_id:
        products.filter(categories=manufacture_id)
    if q:
        products.filter(title__icontains=q)

    context = {
        "categories": categories,
        "category": category,
        "manufactures": manufactures,
        "colors": colors,
        "products": products,
    }
    return render(request, 'product-grid-sidebar-left.html', context)

def user_account(request):
    return render(request, "user-account.html")

def user_register(request):
    if request.method == "POST":
        data = request.POST
        validated_data = {
            "first_name" : data.get("first_name"),
            "last_name" : data.get("last_name"),
            "email" : data.get("email"),
            "password" : data.get("password"),
        }
        Users_Register.objects.create(**validated_data)
        return render(request, "user-register.html")
    else:
        return render(request, "user-register.html")

from django.contrib.auth.hashers import check_password

def user_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = Users_Register.objects.get(email=email)  
        except Users_Register.DoesNotExist:
            return render(request, "user-register.html")

        if check_password(password, user.password):
            user.status = True
            user.save()
            return render(request, "home3.html", {"user": user})
        else:
            return render(request, "user-login.html")

    return render(request, "user-login.html")


def user_reset_password(request):
    return render(request, "user-reset-password.html")

def user_wishlist(request):
    return render(request, "user-wishlist.html")