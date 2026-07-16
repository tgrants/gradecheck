from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from sheets.utils import get_student_scores

from .forms import UserProfileForm, BootstrapPasswordChangeForm


@login_required
def home(request):
	scores = None
	error = None

	if request.user.is_authenticated:
		scores = get_student_scores(request.user.username)
		if scores is None:
			error = "No scores found or something went wrong."

	return render(request, 'home.html', {'scores': scores, 'error': error})


@login_required
def profile_view(request):
	profile_form = UserProfileForm(instance=request.user)
	password_form = BootstrapPasswordChangeForm(request.user)

	if request.method == 'POST':
		if 'update_profile' in request.POST:
			profile_form = UserProfileForm(request.POST, instance=request.user)
			if profile_form.is_valid():
				profile_form.save()
				messages.success(request, 'Your profile has been updated.')
				return redirect('profile')
		elif 'change_password' in request.POST:
			password_form = BootstrapPasswordChangeForm(request.user, request.POST)
			if password_form.is_valid():
				password_form.save()
				messages.success(request, 'Your password has been changed.')
				return redirect('profile')

	return render(request, 'profile.html', {
		'profile_form': profile_form,
		'password_form': password_form,
	})
