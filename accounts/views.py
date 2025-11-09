from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from .forms import UserUpdateForm, ProfileUpdateForm

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Account created successfully!')
            return redirect('profile')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def profile(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, f'Your profile has been updated!')
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'accounts/profile.html', context)

@login_required
def dashboard(request):
    if request.user.profile.role in ['admin', 'author']:
        # Import Post model here to avoid circular imports
        from blog.models import Post, Comment
        
        published_posts = Post.objects.filter(author=request.user, status='published')
        draft_posts = Post.objects.filter(author=request.user, status='draft')
        comments = Comment.objects.filter(user=request.user)
        
        # Get pending comments if user is admin
        pending_comments = []
        if request.user.profile.role == 'admin':
            pending_comments = Comment.objects.filter(approved=False)
        
        context = {
            'published_posts_count': published_posts.count(),
            'draft_posts_count': draft_posts.count(),
            'comments_count': comments.count(),
            'recent_posts': published_posts.order_by('-created_at')[:5],
            'pending_comments': pending_comments,
        }
        return render(request, 'accounts/dashboard.html', context)
    return redirect('home')

@login_required
def manage_roles(request):
    if request.user.profile.role != 'admin':
        messages.error(request, 'You do not have permission to manage roles.')
        return redirect('dashboard')
    
    from django.contrib.auth.models import User
    users = User.objects.exclude(username=request.user.username).select_related('profile')
    
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        new_role = request.POST.get('role')
        if user_id and new_role in ['admin', 'author', 'reader']:
            try:
                user = User.objects.get(id=user_id)
                user.profile.role = new_role
                user.profile.save()
                messages.success(request, f'Updated {user.username}\'s role to {new_role}')
            except User.DoesNotExist:
                messages.error(request, 'User not found.')
        return redirect('manage-roles')
    
    context = {
        'users': users
    }
    return render(request, 'accounts/manage_roles.html', context)
