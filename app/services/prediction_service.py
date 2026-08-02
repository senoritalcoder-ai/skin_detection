import torch
import torch.nn.functional as F
from PIL import Image

from app.model import model
from app.preprocessing import preprocess_image
from app.class_names import CLASS_NAMES

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def predict(image:Image.Image):
    image_tensor = preprocess_image(image)
    image_tensor = image_tensor.to(device)

    with torch.no_grad():
        outputs = model(image_tensor)
        probabilities = F.softmax(outputs,dim=1)
        confidence,predicted = torch.max(probabilities,dim=1)
    predicted_index = predicted.item()
    prediction = CLASS_NAMES[predicted_index]
    confidence = round(confidence.item() * 100,2)
    if confidence < 70:
        return {
          "prediction": "Unknown",
        "confidence": round(confidence, 2),
        "message": "Please upload a valid skin lesion image."
    }
    else:
        return{
        "prediction":prediction,
        "confidence":confidence
    }    
