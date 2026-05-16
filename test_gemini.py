import google.generativeai as genai

genai.configure(
    api_key="AIzaSyAVCmok5PRvqc3QddPRv-zXMpw0NAL_2UU"
)

models = genai.list_models()

for model in models:
    print(model.name)