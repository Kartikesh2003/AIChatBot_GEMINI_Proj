from django.shortcuts import render
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def home(request):
    return render(request, "index.html")

def suggest(request):
    response_list = []

    if request.method == "POST":
        text = request.POST.get("text")

        if text:
            try:
                result = model.generate_content(f"Answer in short clear bullet points:\n{text}")

                response_list = [line.strip(" -•*") for line in result.text.splitlines() if line.strip()]

            except Exception as e:
                response_list = [f"Error: {str(e)}"]

    return render(request, "suggestion.html", {"response": response_list})


       