import pandas as pd

from torch.utils.data import DataLoader

from src.dataset import SkinDataset
from src.transforms import (
    train_transform,
    valid_transform,
    test_transform
)


def get_dataloaders(

        train_csv,
        valid_csv,
        test_csv,

        batch_size=32,

        num_workers=4

):

    train_df = pd.read_csv(train_csv)

    valid_df = pd.read_csv(valid_csv)

    test_df = pd.read_csv(test_csv)

    train_dataset = SkinDataset(

        dataframe=train_df,

        transform=train_transform

    )

    valid_dataset = SkinDataset(

        dataframe=valid_df,

        transform=valid_transform

    )

    test_dataset = SkinDataset(

        dataframe=test_df,

        transform=test_transform

    )

    train_loader = DataLoader(

        train_dataset,

        batch_size=batch_size,

        shuffle=True,

        num_workers=num_workers,

        pin_memory=True

    )

    valid_loader = DataLoader(

        valid_dataset,

        batch_size=batch_size,

        shuffle=False,

        num_workers=num_workers,

        pin_memory=True

    )

    test_loader = DataLoader(

        test_dataset,

        batch_size=batch_size,

        shuffle=False,

        num_workers=num_workers,

        pin_memory=True

    )

    return train_loader, valid_loader, test_loader