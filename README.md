# mt_webapp_backend
Backend for MedTech image processing web application

## Medical Image Enhancement

Python backend for processing medical images using SimpleITK.
Applies filters to enhance arterial or venous phases in CT images.

## Technologies

SimpleITK

NumPy

Pillow (PIL)

## Functionality
Mode	Filter	Purpose
Arterial	Adaptive Histogram Equalization (α=0.4, β=0.4)	Increases image contrast
Venous	Gaussian Smoothing (σ=0.5)	Softens the image
