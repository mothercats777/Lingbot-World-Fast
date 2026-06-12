import requests

# رابط تشغيل نموذج روبيانت لتحويل الصور إلى فيديو
API_URL = "https://api-inference.huggingface.co/models/robbyant/lingbot-world-fast"
HEADERS = {"Authorization": "Bearer YOUR_HF_TOKEN_HERE"}

def generate_video_from_image(image_path):
    with open(image_path, "rb") as f:
        data = f.read()
    response = requests.post(API_URL, headers=HEADERS, data=data)
    return response.content

print("برنامج تشغيل robbyant/lingbot-world-fast جاهز!")
