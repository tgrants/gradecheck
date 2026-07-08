from django import forms
from django.contrib import admin, messages
from django.contrib.admin.models import LogEntry, ADDITION
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.contrib.contenttypes.models import ContentType
from django.db import transaction
from django.shortcuts import render, redirect
from django.urls import path


class BulkUserUploadForm(forms.Form):
	data = forms.CharField(
		widget=forms.Textarea(attrs={"rows": 10, "cols": 80}),
		help_text="Paste users in the format: username,password"
	)

admin.site.unregister(User)

class CustomUserAdmin(UserAdmin):
	change_list_template = "admin/bulk_user_changelist.html"

	def get_urls(self):
		urls = super().get_urls()
		custom_urls = [
			path('bulk-upload/', self.admin_site.admin_view(self.bulk_upload_view), name='bulk-user-upload'),
		]
		return custom_urls + urls

	def bulk_upload_view(self, request):
		if request.method == 'POST':
			form = BulkUserUploadForm(request.POST)
			if form.is_valid():
				raw_data = form.cleaned_data['data']
				lines = [line.strip() for line in raw_data.strip().split('\n') if line.strip()]

				entries = []
				seen_usernames = set()
				duplicate_count = 0
				skipped_count = 0
				for line in lines:
					try:
						username, password = line.split(',', 1)
						username = username.strip()
						if not username:
							messages.error(request, f"Invalid line: '{line}'")
							skipped_count += 1
							continue
						if username in seen_usernames:
							duplicate_count += 1
							continue
						seen_usernames.add(username)
						user = User(username=username)
						user.set_password(password)
						entries.append(user)
					except ValueError:
						messages.error(request, f"Invalid line: '{line}'")
						skipped_count += 1

				if entries:
					existing = set(
						User.objects.filter(username__in=[e.username for e in entries])
						.values_list('username', flat=True)
					)
					to_create = [e for e in entries if e.username not in existing]
					duplicates_in_db = len(entries) - len(to_create)
					duplicate_count += duplicates_in_db

					with transaction.atomic():
						User.objects.bulk_create(to_create)
						LogEntry.objects.create(
							user_id=request.user.pk,
							content_type_id=ContentType.objects.get_for_model(User).pk,
							object_id=str(to_create[0].pk),
							object_repr=f"Bulk created {len(to_create)} users",
							action_flag=ADDITION,
							change_message=f"Bulk created users: {', '.join([u.username for u in to_create])}"
						)
					created_count = len(to_create)
				else:
					created_count = 0

				msg = f"Successfully created {created_count} users."
				if duplicate_count:
					msg += f" Skipped {duplicate_count} duplicate(s)."
				if skipped_count:
					msg += f" {skipped_count} line(s) skipped as invalid."
				messages.success(request, msg)
				return redirect('..')
		else:
			form = BulkUserUploadForm()
		context = {
			'form': form,
			'title': 'Bulk Upload Users'
		}
		return render(request, 'admin/bulk_user_upload.html', context)

admin.site.register(User, CustomUserAdmin)
