from django.shortcuts import render, redirect
from Donations.models import *
from .forms import *

from django.contrib.auth.decorators import login_required


# Create your views here.

@login_required(login_url='signin')
def DonationRequest(request):

    form = DonationRequestForm
    if request.method == 'POST':
        form = DonationRequestForm(request.POST,request.FILES)
        if form.is_valid():
            # form.save(commit=False)
            form.save()
            return redirect('showrequest')
        else:
            form = DonationRequestForm

    context = {
        'form':form
    }

    return render(request, "mainTemplate/request.html",context)


def panel(request):
    donation_requests = DonationRequest.objects.all().order_by('requestedAmount')
    projectDonation = ProjectDonation.objects.all().order_by('projectName')

    CONTEXT = {

        'DonationRequest': donation_requests,
        'ProjectDonation': projectDonation
    }
    return render(request, "profile/panel.html", CONTEXT)


@login_required(login_url='signin')
def Donation(request):
    form = DonationForm
    if request.method == 'POST':
        form = DonationForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('showdonation')
        else:
            form = DonationForm()

    context = {
        'form': form
    }

    return render(request, 'zakatTemplate/donationForm.html', context)


@login_required(login_url='signin')
def Zakat(request):

    form = ZakatForm
    if request.method == 'POST':
        form = ZakatForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('showzakat')
        else:
            form = ZakatForm()
    context = {

        'form':form
    }

    return render(request, 'zakatTemplate/zakatForm.html', context)
