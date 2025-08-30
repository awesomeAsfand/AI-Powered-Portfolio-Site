from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from .story_generator import generate_answer
from django.shortcuts import render
from .forms import AskaiForm, ContactForm
from django.http import HttpResponseRedirect
from .models import Project, Articles
import os
from openai import OpenAI
from dotenv import load_dotenv
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail
from django.contrib import messages


def homepage(request):
    form = ContactForm()
    ask_form = AskaiForm()
    project = Project.objects.all()
    articles_list = Articles.objects.all()
    context = {'form': form, 'ask_form': ask_form, 'project': project, 'articles_list': articles_list}
    return render(request, 'djai/homepage.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            send_mail(
                subject=f"New email from {name}",
                message=f"Message:\n{message}\n\nFrom: {email}",
                from_email='asfand.asfand@gmail.com',
                recipient_list=['asfand.asfand@gmail.com'],
                fail_silently=False,

            )
            form.save()
            messages.success(request, '✅ Your message was sent successfully')
            form = ContactForm()  # Clear form after success
        else:
            messages.error(request, '❌ Message not sent, please try again')

        if request.headers.get('HX-Request'):
            return render(request, 'djai/partials/messages.html')

        return render(request, 'djai/homepage.html', {'form': form})

    return render(request, 'djai/homepage.html', {'form': ContactForm()})


def askai(request):
    ai_response = None
    if request.method == 'POST':
        ask_form = AskaiForm(request.POST)
        if ask_form.is_valid():
            user_question = ask_form.cleaned_data['question']
            ai_response = generate_answer(user_question)
            if request.headers.get('HX-Request'):
                return render(request, 'djai/partials/ai_response.html',
                              {'ai_response': ai_response})
            return HttpResponseRedirect('/')

    ask_form = AskaiForm()
    context = {'ask_form': ask_form}
    return render(request, 'djai/chat.html', context)


def project(request):
    project = Project.objects.all()
    return render(request, 'djai/homepage.html', {'project': project})


def article_detail(request, pk):
    article_detail = get_object_or_404(Articles, pk=pk)
    return render(request, 'djai/article_detail.html', {'article_detail': article_detail})


def get_response_for_ai(request):
    pass
