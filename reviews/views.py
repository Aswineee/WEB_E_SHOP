from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Review
from .forms import ReviewForm
from products.models import Product
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

def index(request):
    reviews = Review.objects.all()  # Fetch all reviews
    return render(request, 'reviews/index.html', {'reviews': reviews})


@login_required
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    user_review = Review.objects.filter(product=product, user=request.user).first()
    
    if request.method == 'POST':
        if user_review:
            form = ReviewForm(request.POST, instance=user_review)
        else:
            form = ReviewForm(request.POST)
            
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()
            return redirect('product_detail', product_id=product.id)
    else:
        form = ReviewForm(instance=user_review)

    return render(request, 'reviews/add_review.html', {'form': form, 'product': product})

def product_reviews(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    reviews = Review.objects.filter(product=product)
    return render(request, 'reviews/product_reviews.html', {'reviews': reviews, 'product': product})
