# Skin Diseases (Datasets 15 and 16)

## Overview

This section covers the classification of skin diseases using the following methods:

- **Ensemble methods:** bagging, boosting and stacking on both datasets.
- **Neural networks:** a tuned ANN for each dataset.
- **CNN:** three convolutional models trained on the skin images, including one using transfer learning.
- **Explainable AI:** permutation importance and SHAP on the Dermatology ANN.

## Notebooks

| Notebook | Content |
|---|---|
| `Bagging.ipynb` | Decision Tree, Bagging, Random Forest, Extra Trees, Random Subspace |
| `Boosting_py.ipynb` | AdaBoost, CatBoost, LightGBM |
| `Stacking.ipynb` | Two-level and multi-level stacking |
| `MLProject_ANN.ipynb` | ANN tuned with Optuna, and XAI |
| `ML_ProjectCNN.ipynb` | Three CNN models |

## Datasets

- **HAM10000:** 10,015 dermatoscopic images of skin lesions in 7 classes. The ensembles and ANN use a tabular version of it, and the CNN uses the images.
- **Dermatology:** 366 patients described by 34 clinical and tissue features, in 6 disease classes.

![Class distribution](images/class_distribution.png)

HAM10000 is very imbalanced: about 67% of the images are `nv` (moles). For this reason **macro F1**, which counts every class equally, is reported as well as accuracy.

![Sample images](images/sample_images.png)

## Ensemble Methods

- **Bagging** trains many models on random samples and combines their votes.
- **Boosting** trains models one after another, each correcting the previous errors.
- **Stacking** trains a final model on the predictions of other models.

| Model | HAM10000 Accuracy | HAM10000 Macro F1 | Dermatology Accuracy |
|---|---|---|---|
| Decision Tree, baseline (tuned) | 67.5% | 0.272 | 98.6% |
| Bagging (tuned) | 72.1% | 0.273 | 98.6% |
| Random Forest (tuned) | 70.1% | 0.225 | 98.6% |
| Extra Trees (tuned) | 69.4% | 0.190 | 98.6% |
| Random Subspace (default) | 70.5% | **0.315** | 98.6% |
| AdaBoost (tuned) | 64.9% | 0.309 | 98.6% |
| CatBoost (tuned) | 71.9% | 0.286 | 98.6% |
| LightGBM (default) | **72.9%** | 0.299 | 97.3% |
| Stacking, two-level | 70.9% | 0.244 | 97.3% |
| Stacking, multi-level | 70.7% | 0.239 | 98.6% |

LightGBM was the most accurate on HAM10000, and Random Subspace handled the classes most evenly.

## Artificial Neural Networks (ANN)

Optuna was used to choose the number of layers, neurons, dropout and learning rate.

| | HAM10000 | Dermatology |
|---|---|---|
| Hidden layers | 224, 352, 480, 192 | 24, 64, 40 |
| Test accuracy | 63.0% | 98.6% |
| Test macro F1 | 0.327 | 0.985 |

**HAM10000 confusion matrix.** Class 3 is recognised well (93%), but classes 2 and 4 are never predicted.

![HAM10000 ANN](images/ann_ham10000.png)

**Dermatology confusion matrix.** Only 1 of 74 patients is misclassified.

![Dermatology ANN](images/ann_dermatology.png)

## Explainable AI (XAI)

XAI shows what the model relies on, so a doctor can check that its decisions make sense.

**Permutation importance** shuffles one feature and measures the accuracy lost. `itching`, `koebner` and `fibrosis_papillary_dermis` matter most.

![Permutation importance](images/xai_permutation.png)

**SHAP** measures how much each feature changes the predictions. `thinning_suprapapillary`, `fibrosis_papillary_dermis` and `koebner` lead.

![SHAP importance](images/xai_shap.png)

**One patient.** Patient 25 was correctly predicted as class 2 (lichen planus). Signs that are present, such as `polygonal_papules` and `oral_mucosal`, support this, and so does the absence of others, such as `elongation_rete`.

![SHAP for one patient](images/xai_patient.png)

## Convolutional Neural Networks (CNN)

The CNNs learn directly from the images (9,107 available), split 70/15/15 so that the same lesion is never in two sets. All three use class weights.

### Model 1: baseline

![CNN model 1](images/cnn_v1_slide.png)

![CNN model 1 accuracy](images/cnn_v1_accuracy.png)

### Model 2: augmented

![CNN model 2](images/cnn_v2_slide.png)

![CNN model 2 accuracy](images/cnn_v2_accuracy.png)

**Why is model 2 worse?** It underfits: its training accuracy stayed near 50%. It is much smaller (about 112,000 parameters against 7.4 million), global average pooling drops position information, and its validation accuracy was very unstable. Since several things changed at once, no single cause can be identified.

### Model 3: transfer learning (MobileNetV2)

Model 3 reuses **MobileNetV2**, a network already trained on the ImageNet photo collection. Its layers are frozen, and only a new output layer learns to recognise the 7 lesion classes.

| Step | Details |
|---|---|
| Input | 224 × 224 RGB image |
| Augmentation | Random horizontal flip, rotation and zoom |
| Rescaling | Pixel values from -1 to 1 |
| MobileNetV2 (frozen) | Extracts image features |
| Global average pooling | Gives 1,280 values |
| Dropout (0.3) | Limits overfitting |
| Dense + softmax | 7 class probabilities |

It has 2,266,951 parameters, of which only **8,967 are trained**. Training used Adam (learning rate 0.001) for 10 epochs, with early stopping and model saving based on validation macro F1.

![CNN model 3 accuracy](images/cnn_v3_accuracy.png)

| Best epoch (8 of 10), validation set | Result |
|---|---|
| Accuracy | 67.3% |
| Macro F1 | 0.361 |
| Loss | 0.972 |

| Test set | Model 1 | Model 2 | Model 3 |
|---|---|---|---|
| Accuracy | 60.5% | 44.8% | **69.4%** |
| Loss | 1.094 | 1.440 | **0.916** |
| Macro F1 | not measured | not measured | 0.450 |

Model 3 is the best CNN. It is the only one of the three above the 67.6% obtained by always predicting `nv` on the test set, although only by about 2 points. It also trains more steadily than model 2. Its macro F1 of 0.450 shows that rare classes are still difficult.

## Conclusion

- The Dermatology dataset is easy to classify, with 97–99% accuracy, although the test set is small.
- HAM10000 is much harder because of class imbalance. Rare classes are often missed.
- The test sets differ between the ensembles, ANN and CNN, so their scores are not directly comparable.
- Among the CNNs, transfer learning with MobileNetV2 gave the best result: 69.4% test accuracy.
- Next steps: handle the imbalance better, apply XAI to HAM10000 and fine-tune the upper layers of MobileNetV2.
