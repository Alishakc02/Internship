# Cats vs Dogs CNN

A Convolutional Neural Network (CNN) project for classifying images of cats and dogs using TensorFlow and Keras.

## Dataset

The dataset used for this project is the **Dogs vs Cats** dataset from Kaggle.

**Dataset:** [Dogs vs Cats Dataset – Kaggle](https://www.kaggle.com/datasets/salader/dogsvscats?utm_source=chatgpt.com)

## Technologies Used

* Python
* TensorFlow
* Keras
* OpenCV
* NumPy
* Matplotlib

## Model

The CNN model consists of:

* Convolutional layers
* Batch Normalization
* Max Pooling
* Dense layers
* Dropout
* Sigmoid output layer

## Preprocessing

* Images resized to `256 × 256`
* Pixel values normalized from `0–255` to `0–1`
* Training and validation datasets created using TensorFlow/Keras

## Training

The model is trained using:

* Optimizer: Adam
* Loss: Binary Crossentropy
* Metric: Accuracy
* Epochs: 10
  


## Prediction

The trained model can classify a new image as either:

* Cat
* Dog

The prediction is made using a sigmoid output with a threshold of `0.5`.
