from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from packages.models import Package

def home(request):
    """
    Entry point. Sends a signed-in user to the right place for their
    role, and everyone else to the login page.
    """
    if request.user.is_authenticated:
        if hasattr(request.user, "staffprofile") or request.user.is_staff:
            return redirect("staff_dashboard")
        if hasattr(request.user, "resident"):
            return redirect("resident_packages")
    return render(request, "packages/home.html")


@login_required
def staff_dashboard(request):
    """Action menu for property staff. Views are built out in Sprint 2."""
    return render(request, "packages/staff_dashboard.html")


@login_required
def resident_packages(request):
    """
    A resident's own packages.

    The queryset is filtered by request.user, never by an identifier
    taken from the URL. This is the Milestone 3 authorization rule.
    """
    resident = getattr(request.user, "resident", None)
    packages = []
    if resident is not None:
        packages = resident.packages.filter(status="HELD").order_by("logged_at")
    return render(
        request,
        "packages/resident_packages.html",
        {"packages": packages, "resident": resident},
    )

@login_required
def package_list(request):
    staff_profile = getattr(request.user, "staffprofile", None)
    if staff_profile is None:
        return redirect("home")

    packages = (
        Package.objects.filter(
            resident__property=staff_profile.property,
            status=Package.STATUS_HELD,
        )
        .order_by("logged_at")
    )

    return render(
        request,
        "packages/package_list.html",
        {
            "packages": packages,
            "property": staff_profile.property,
        },
    )
    
@login_required
def staff_intake(request):
    return render(request, "packages/staff_intake.html")


@login_required
def mark_pickup(request):
    return render(request, "packages/staff_mark_pickup.html")
