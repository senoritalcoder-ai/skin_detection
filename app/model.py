import torch
import torch.nn as nn
from torchvision import models
from torchvision.models import EfficientNet_B0_Weights
from app.config import MODEL_PATH

NUM_CLASSES = 7
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def load_model():
    """
    Load the trained model EfficientNet-B0 model.
    """
    model = models.efficientnet_b0(weights=EfficientNet_B0_Weights.DEFAULT)
    model.classifier[1] = nn.Linear(model.classifier[1].in_features,NUM_CLASSES)
    model.load_state_dict(
        torch.load(
            MODEL_PATH,
            map_location=device
        )
    )
    model.to(device)
    model.eval()
    return model


model = load_model()