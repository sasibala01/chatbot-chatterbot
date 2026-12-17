from django.shortcuts import render
from django.http import JsonResponse
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

bot = ChatBot('SasiBot')
trainer = ChatterBotCorpusTrainer(bot)
trainer.train('chatterbot.corpus.english')

def home(request):
    return render(request, 'chat.html')

def get_reply(request):
    msg = request.GET.get('msg', '')
    reply = str(bot.get_response(msg))
    return JsonResponse({'reply': reply})
