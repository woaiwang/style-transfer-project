import torch
import torch.nn as nn
import scipy.io
import numpy as np

class VGG19(nn.Module):
    def __init__(self, param_path):
        super(VGG19, self).__init__()
        self.param_path = param_path
        # 定义 VGG19 的卷积部分结构
        self.features = self._make_layers()
        # 加载 .mat 权重
        self._load_weights_from_mat()
        
        # 冻结参数，不进行训练
        for param in self.parameters():
            param.requires_grad = False
            
    def _make_layers(self):
        # VGG19 结构配置: 'M' 代表 MaxPool
        cfg = [64, 64, 'M', 128, 128, 'M', 256, 256, 256, 256, 'M', 
               512, 512, 512, 512, 'M', 512, 512, 512, 512, 'M']
        layers = []
        in_channels = 3
        for v in cfg:
            if v == 'M':
                layers += [nn.MaxPool2d(kernel_size=2, stride=2)]
            else:
                conv2d = nn.Conv2d(in_channels, v, kernel_size=3, padding=1)
                layers += [conv2d, nn.ReLU(inplace=True)]
                in_channels = v
        return nn.Sequential(*layers)

    def forward(self, x):
        # 返回风格迁移需要的特定层的输出
        # 通常使用: relu1_1, relu2_1, relu3_1, relu4_1, relu5_1 (风格)
        # 和 relu4_2 (内容)
        
        results = {}
        # 映射层索引到名称 (根据 cfg 结构推算)
        # 0:conv1_1, 1:relu1_1, 2:conv1_2, 3:relu1_2, 4:pool1
        # 5:conv2_1, 6:relu2_1 ...
        
        layer_map = {
            '1': 'relu1_1',
            '6': 'relu2_1',
            '11': 'relu3_1',
            '20': 'relu4_1',
            '22': 'relu4_2', # 内容层
            '29': 'relu5_1'
        }
        
        for name, layer in self.features.named_children():
            x = layer(x)
            if name in layer_map:
                results[layer_map[name]] = x
        return results

    def _load_weights_from_mat(self):
        try:
            print(f"Loading weights from {self.param_path}...")
            mat = scipy.io.loadmat(self.param_path)
            mat_layers = mat['layers'][0]
            
            # 遍历 PyTorch 的层，填入 .mat 的权重
            pt_layer_idx = 0
            
            # 这里的逻辑是匹配 .mat 文件中 conv 层的顺序
            for i in range(len(mat_layers)):
                layer_type = mat_layers[i][0][0][1][0] # 获取层类型名称
                if 'conv' in layer_type:
                    # 找到 PyTorch 中下一个 Conv2d 层
                    while not isinstance(self.features[pt_layer_idx], nn.Conv2d):
                        pt_layer_idx += 1
                    
                    # 提取权重和偏置
                    weights = mat_layers[i][0][0][2][0][0] # shape: (3, 3, in, out)
                    bias = mat_layers[i][0][0][2][0][1]    # shape: (out,)
                    
                    # 转换维度: .mat (H, W, In, Out) -> PyTorch (Out, In, H, W)
                    weights = np.transpose(weights, (3, 2, 0, 1))
                    bias = bias.reshape(-1)
                    
                    # 赋值
                    self.features[pt_layer_idx].weight.data = torch.from_numpy(weights).float()
                    self.features[pt_layer_idx].bias.data = torch.from_numpy(bias).float()
                    
                    pt_layer_idx += 1
            print("Weights loaded successfully.")
            
        except Exception as e:
            print(f"Error loading .mat file: {e}")
            print("Make sure 'imagenet-vgg-verydeep-19.mat' is in backend/models/")
            raise e