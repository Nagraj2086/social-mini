from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import JsonResponse

from django.contrib.auth.models import User
from .models import *



# Create your views here.


def register(request):
    if request.user.is_authenticated:
        return redirect('feed')
    if request.method=='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('feed')
    else:
        form=UserCreationForm()
    return render(request,'registration/register.html',{'form':form})

@login_required
def feed(request):
    if request.method=='POST':
        content=request.POST.get('content','').strip()
        if content:
            Post.objects.create(author=request.user,content=content)
        return redirect('feed')
    posts=Post.objects.select_related('author').prefetch_related('likes','comments__author').all()
    return render(request,'feed.html',{'posts':posts})

@login_required
def profile_view(request,username):
    target_user=get_object_or_404(User,username=username)
    profile,_=Profile.objects.get_or_create(user=target_user)
    if request.method=='POST' and request.user==target_user:
        profile.bio=request.POST.get('bio','').strip()
        profile.save()
        return redirect('profile',username=username)
    posts=target_user.posts.prefetch_related('likes','comments__author').all()
    is_following=profile.followers.filter(id=request.user.id).exists()
    following_count=target_user.following.count()
    return render(request,'profile.html',{'target_user':target_user,'profile':profile,'posts':posts,'is_following':is_following,'following_count':following_count,})

@login_required
@require_POST
def add_comment(request,pk):
    post=get_object_or_404(Post,pk=pk)
    text=request.POST.get('text','').strip()
    if text:
        Comment.objects.create(post=post,author=request.user,text=text)
    return redirect(request.META.get('HTTP_REFERER','feed'))


@login_required
@require_POST
def toggle_like(request,pk):
    post=get_object_or_404(Post,pk=pk)
    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove()
        liked=False
    else:
        post.likes.add(request.user)
        liked=True
    return JsonResponse({'liked':liked,'count':post.likes.count()})


@login_required
@require_POST
def toggle_follow(request, username):
    target_user = get_object_or_404(User, username=username)
    profile, _ = Profile.objects.get_or_create(user=target_user)
    if target_user != request.user:
        if profile.followers.filter(id=request.user.id).exists():
            profile.followers.remove(request.user)
            following = False
        else:
            profile.followers.add(request.user)
            following = True
        return JsonResponse({'following': following, 'count': profile.followers.count()})
    return JsonResponse({'error': 'Cannot follow yourself'}, status=400)