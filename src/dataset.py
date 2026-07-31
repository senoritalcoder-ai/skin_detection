import torch
from torch.utils.data import Dataset
from PIL import Image
import os

class SkinDataset(Dataset):

    def __init__(self, dataframe, transform=None):

        self.dataframe = dataframe
        self.transform = transform

    def __len__(self):

        return len(self.dataframe)

    def __getitem__(self, index):

      

        image_path = self.dataframe.iloc[index]["image_path"]

        # Prefix the correct base folder
        image_path = os.path.join("..", "data", "raw", image_path)

        image = Image.open(image_path).convert("RGB")

        label = self.dataframe.iloc[index]["label"]

        image = Image.open(image_path).convert("RGB")

        if self.transform:

            image = self.transform(image)

        return image, torch.tensor(label, dtype=torch.long)