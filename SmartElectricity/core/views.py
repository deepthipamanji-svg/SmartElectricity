def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            Profile.objects.update_or_create(
                user=user,
                defaults={
                    "phone": form.cleaned_data.get("phone", ""),
                    "role": "consumer",
                }
            )

            login(request, user)
            messages.success(request, "Account created successfully.")
            return redirect("dashboard")

    else:
        form = RegisterForm()

    return render(
        request,
        "core/form_page.html",
        {
            "form": form,
            "heading": "Create consumer account",
        }
    )