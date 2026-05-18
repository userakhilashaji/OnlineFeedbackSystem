from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from users.models import Profile
from .models import Feedback


@login_required
def give_feedback(request):

    teacher_profiles = Profile.objects.filter(role='teacher')

    if request.method == "POST":

        teacher = request.POST.get("teacher")
        teaching = request.POST.get("teaching")
        communication = request.POST.get("communication")
        punctuality = request.POST.get("punctuality")
        comment = request.POST.get("comment")

        # Validation

        if not teaching or not communication or not punctuality:

            messages.error(
                request,
                "Please fill all rating fields."
            )

            return render(
                request,
                "give_feedback.html",
                {"teacher_profiles": teacher_profiles}
            )

        Feedback.objects.create(

            student=request.user,
            teacher_id=teacher,
            teaching=teaching,
            communication=communication,
            punctuality=punctuality,
            comment=comment

        )

        messages.success(
            request,
            "Feedback submitted successfully!"
        )

        return redirect("give_feedback")

    return render(
        request,
        "give_feedback.html",
        {"teacher_profiles": teacher_profiles}
    )

@login_required
def feedback_report(request):

    teacher_profiles = Profile.objects.filter(role='teacher')

    feedbacks = Feedback.objects.all()

    teacher_id = request.GET.get('teacher')

    if teacher_id:
        feedbacks = feedbacks.filter(teacher_id=teacher_id)

    return render(
        request,
        'feedback_report.html',
        {
            'feedbacks': feedbacks,
            'teacher_profiles': teacher_profiles
        }
    )