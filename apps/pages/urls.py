from django.urls import path
from . import views
 
urlpatterns = [
    path("",views.home3,name = "home"),
    path("about/",views.about,name = "about"),
    path("not-found/",views.custom_404,name = "not-found"),
    path("blog-detail/",views.blog_detail,name = "blog-detail"),
    path("blog-left/",views.blog_list_left,name = "blog-left"),
    path("contact/",views.contact,name = "contact"),
    path("product-cart/",views.product_cart,name = "product-cart"),
    path("product-checkout/",views.product_checkout,name = "product-checkout"),
    path("product-detail/",views.product_detail,name = "product-detail"),
    path("product-left/",views.product_grid_left,name = "product-left"),
    path("account/",views.user_account,name = "account"),
    path("password/",views.user_reset_password,name = "password"),
    path("register/",views.user_register,name = "register"),
    path("login/",views.user_login,name = "login"),
    path("wishlist/",views.user_wishlist,name = "wishlist"),

    
]