from django.shortcuts import render
from googletrans import Translator, LANGUAGES

def translate_view(request):
    translator = Translator()
    translated_text = ''
    text = ''
    source_lang = ''
    target_lang = ''
    languages = LANGUAGES

    if request.method == 'POST':
        text = request.POST.get('text', '')
        source_lang = request.POST.get('source_lang', '')
        target_lang = request.POST.get('target_lang', '')

        if text and target_lang:
            if source_lang == 'auto' or source_lang == '':
                # Auto detect source language
                detected = translator.detect(text)
                source_lang = detected.lang
            try:
                translation = translator.translate(text, src=source_lang, dest=target_lang)
                translated_text = translation.text
            except Exception as e:
                translated_text = f"Error: {str(e)}"

    context = {
        'translated_text': translated_text,
        'text': text,
        'source_lang': source_lang,
        'target_lang': target_lang,
        'languages': languages,
    }
    return render(request, 'index.html', context)
