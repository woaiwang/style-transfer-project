from stu_upload.layers import ConvolutionalLayer, MaxPoolingLayer
import numpy as np

class ContentLossLayer:
    def __init__(self):
        self.loss = None
        self.grad = None

    def forward(self, input, target):
        self.loss = np.mean((input - target) ** 2)
        return self.loss

    def backward(self, input, target):
        self.grad = 2 * (input - target) / input.size
        return self.grad

class StyleLossLayer:
    def __init__(self):
        self.loss = None
        self.grad = None

    def forward(self, input, target):
        input_gram = self.gram_matrix(input)
        target_gram = self.gram_matrix(target)
        self.loss = np.mean((input_gram - target_gram) ** 2)
        return self.loss

    def backward(self, input, target):
        input_gram = self.gram_matrix(input)
        target_gram = self.gram_matrix(target)
        self.grad = 2 * (input_gram - target_gram) / input.size
        return self.grad

    def gram_matrix(self, input):
        b, c, h, w = input.shape
        features = input.view(b, c, h * w)
        gram = features.bmm(features.transpose(1, 2))
        return gram.div(c * h * w)

class ConvolutionalLayer:
    def __init__(self, in_channels, out_channels, kernel_size, stride=1, padding=0):
        self.in_channels = in_channels
        self.out_channels = out_channels
        self.kernel_size = kernel_size
        self.stride = stride
        self.padding = padding
        self.weights = np.random.randn(out_channels, in_channels, kernel_size, kernel_size) * 0.01
        self.bias = np.zeros(out_channels)

    def forward(self, input):
        # Implement forward pass for convolution
        pass

    def backward(self, grad_output):
        # Implement backward pass for convolution
        pass

class MaxPoolingLayer:
    def __init__(self, kernel_size, stride):
        self.kernel_size = kernel_size
        self.stride = stride

    def forward(self, input):
        # Implement forward pass for max pooling
        pass

    def backward(self, grad_output):
        # Implement backward pass for max pooling
        pass