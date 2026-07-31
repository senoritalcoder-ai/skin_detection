## Class Distribution

The HAM10000 dataset contains 10,015 dermoscopic images across 7 skin lesion classes.

The class distribution is highly imbalanced:

- Nevus (nv): 6705 images (66.95%)
- Melanoma (mel): 1113 images (11.11%)
- Benign Keratosis (bkl): 1099 images (10.97%)
- Basal Cell Carcinoma (bcc): 514 images (5.13%)
- Actinic Keratosis (akiec): 327 images (3.27%)
- Vascular Lesions (vasc): 142 images (1.42%)
- Dermatofibroma (df): 115 images (1.15%)

This imbalance may bias the model toward the majority class. Therefore, techniques such as weighted loss, data augmentation, stratified splitting, and metrics beyond accuracy will be considered.

## Image Dimensions

All images in the HAM10000 dataset have a consistent resolution of **600×450 pixels**.

No inconsistent image sizes were found during EDA.

Since pretrained CNN models such as ResNet and EfficientNet require fixed-size inputs, all images will be resized to **224×224** during preprocessing.

## Patient Age

- Total records: 10015
- Age available: 9958
- Missing age values: 57
- Mean age: 51.86 years
- Median age: 50 years
- Most patients fall between 40 and 65 years.

Age was analyzed for dataset understanding only and was not used as an input feature for the CNN.

---

## Gender Distribution

- Male: 5406
- Female: 4552
- Unknown: 57

The gender distribution is relatively balanced with very few unknown values.

---

## Lesion Localization

Most lesions occur on:

- Back
- Lower Extremity
- Trunk

Very few samples belong to rare locations such as acral and genital regions.

Localization metadata was analyzed for understanding the dataset but was not used as input to the CNN model.

### Missing Image Files

During metadata verification, 2 records were found without corresponding image files.

Since they represented only about 0.02% of the dataset, these records were removed before model training to ensure data consistency.

## Image Quality Analysis

### Observations

- All images are RGB dermoscopic images.
- Lesions are generally centered.
- Some images contain body hair crossing the lesion.
- A few images have uneven illumination.
- Background skin color varies across patients.
- Lesion sizes vary considerably.
- No severely blurred or unreadable images were observed.

### Impact on Model

- Images will be resized to 224×224.
- Pixel values will be normalized.
- Data augmentation will improve robustness to real-world variations.