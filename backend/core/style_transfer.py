import torch
import torch.optim as optim
from torchvision import transforms
from PIL import Image
import numpy as np
import os
from core.vgg19 import VGG19

class StyleTransfer:
    def __init__(self, model_path):
        self.device = torch.device("cpu") # 强制使用 CPU
        self.model = VGG19(model_path).to(self.device)
        self.model.eval()
        
        # 图像预处理
        self.imsize = 224  # 在笔记本CPU上，建议不要超过 256
        self.loader = transforms.Compose([
            transforms.Resize((self.imsize, self.imsize)),
            transforms.ToTensor(),
        ])
        self.unloader = transforms.ToPILImage()
        
        # 风格迁移参数
        self.style_layers = ['relu1_1', 'relu2_1', 'relu3_1', 'relu4_1', 'relu5_1']
        self.content_layers = ['relu4_2']
        self.style_weight = 1000000
        self.content_weight = 1

    def image_loader(self, image_name):
        image = Image.open(image_name).convert('RGB')
        image = self.loader(image).unsqueeze(0)
        return image.to(self.device, torch.float)

    def gram_matrix(self, input):
        a, b, c, d = input.size() 
        features = input.view(a * b, c * d)
        G = torch.mm(features, features.t())
        return G.div(a * b * c * d)

    def transfer(self, content_path, style_path=None):
        # 1. 准备图片
        content_img = self.image_loader(content_path)
        
        # 如果没有提供风格图，使用默认的梵高星空图
        if style_path is None:
            # 假设你放了一张梵高图在这里
            style_path = os.path.join(os.path.dirname(content_path), '../style_images/vangogh.jpg')
            if not os.path.exists(style_path):
                # 如果找不到，就用内容图自己做风格（虽然没意义，但防止报错）
                print("Warning: Style image not found, using content image as style.")
                style_img = content_img.clone()
            else:
                style_img = self.image_loader(style_path)
        else:
            style_img = self.image_loader(style_path)

        # 2. 提取目标特征
        with torch.no_grad():
            style_features = self.model(style_img)
            content_features = self.model(content_img)
            
        style_grams = {layer: self.gram_matrix(style_features[layer]) for layer in self.style_layers}
        content_target = content_features[self.content_layers[0]]

        # 3. 初始化输入图像（从内容图开始，收敛更快）
        input_img = content_img.clone()
        optimizer = optim.LBFGS([input_img.requires_grad_()])

        print('Optimizing...')
        run = [0]
        while run[0] <= 100: # 迭代100次，CPU上大约需要1-2分钟
            def closure():
                input_img.data.clamp_(0, 1)
                optimizer.zero_grad()
                
                features = self.model(input_img)
                
                style_score = 0
                content_score = 0

                for sl in self.style_layers:
                    target_gram = style_grams[sl]
                    current_gram = self.gram_matrix(features[sl])
                    style_score += torch.nn.functional.mse_loss(current_gram, target_gram)
                
                for cl in self.content_layers:
                    content_score += torch.nn.functional.mse_loss(features[cl], content_target)

                style_score *= self.style_weight
                content_score *= self.content_weight

                loss = style_score + content_score
                loss.backward()

                run[0] += 1
                if run[0] % 20 == 0:
                    print(f"Run {run[0]}: Style Loss : {style_score.item():4f} Content Loss: {content_score.item():4f}")

                return style_score + content_score

            optimizer.step(closure)

        # 4. 保存结果
        input_img.data.clamp_(0, 1)
        output_data = input_img.cpu().squeeze(0)
        output_image = self.unloader(output_data)
        
        # 生成文件名
        filename = 'stylized_' + os.path.basename(content_path)
        return output_image, filename

if __name__ == "__main__":
    content_image_path = '../static/input/content.jpg'
    style_image_path = '../static/input/style.jpg'
    model_path = '../models/imagenet-vgg-verydeep-19.mat'

    style_transfer = StyleTransfer(model_path)
    output_image, filename = style_transfer.transfer(content_image_path, style_image_path)
    output_image.save(os.path.join('../static/output', filename))