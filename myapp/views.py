from django.shortcuts import render

def profile(request):
    context = {
        'name': 'Khaled Amgad',
        'bio': 'I am a Computer Science student passionate about AI, machine learning, and web development.',
        'skills': ['Python', 'Django', 'HTML', 'CSS', 'JavaScript'],
    }
    return render(request, 'profile.html', context)
