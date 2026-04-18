import speech_recognition as sr
import pyttsx3
from googletrans import Translator
#function to speak
def speak(text,lang="en"):
    engine=pyttsx3.init()
    #speed of speech
    engine.setProperty('rate',170)
    voices=engine.getProperty('voices')
    #voice for english and voice for other languages
    if lang=='en':
        engine.setProperty('voice',voices[0].id)
    else:
        engine.setProperty('voice',voices[1].id)
    engine.say(text)
    engine.runAndWait()
#speech to text function
def transcribe():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Please start speaking...")
        audio=r.listen(source)
    try:
        print("Transcribing...")
        text=r.recognize_google(audio,language="en-US")
        print(f"You said:{text}")
        return text
    except sr.UnknownValueError:
        print("Couldn't understand.Sorry")
    except sr.RequestError as e:
        print(f'API Error:{e}')
    return ""
#translation function
def translation(text,target_language='ar'):
    translate=Translator()
    translatedtext=translate.translate(text,dest=target_language)
    print(f'Translated text:{translatedtext.text}')
    return translatedtext.text
#display language options
def displaylang():
    print('Choose A Language:')
    print("1. Arabic(ar)")
    print('2. French(fr)')
    print('3.Chinese(Simplified)(zh-ch)')
    print('4.Swahili(sw)')
    print('5. Korean(ko)')
    print("6. Japanese(ja)")
    print('7. Italian(it)')
    choice=input("Please enter the language number:")
    language_dict={
    '1':'ar',
    '2':'fr',
    '3':'zh-ch',
    '4':'sw',
    '5':'ko',
    '6':'ja',
    '7':'it'
    }
    return language_dict.get(choice,'ar')
def run():
    target_language=displaylang()
    original_text=transcribe()
    if original_text:
        translated_text=translation(original_text,target_language=target_language)
        speak(translated_text,lang=target_language)
        print("Translation complete")
run()