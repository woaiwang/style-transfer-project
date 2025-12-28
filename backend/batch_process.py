import os
import requests
import time
from core.style_transfer import StyleTransfer
from PIL import Image

# 配置
NUM_IMAGES = 50
INPUT_DIR = os.path.join(os.getcwd(), 'static/test_input')
OUTPUT_DIR = os.path.join(os.getcwd(), 'static/test_output')
STYLE_IMAGE_PATH = os.path.join(os.getcwd(), 'static/style_images/vangogh.jpg')
MODEL_PATH = os.path.join(os.getcwd(), 'models/imagenet-vgg-verydeep-19.mat')

# 确保目录存在
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(os.path.dirname(STYLE_IMAGE_PATH), exist_ok=True)

def check_model_file():
    """检查模型文件是否正常"""
    if not os.path.exists(MODEL_PATH):
        print(f"❌ 错误: 找不到模型文件 {MODEL_PATH}")
        return False
    
    file_size = os.path.getsize(MODEL_PATH)
    if file_size < 100 * 1024 * 1024:
        print(f"❌ 错误: 模型文件太小 ({file_size/1024/1024:.2f} MB)。")
        return False
    return True

def ensure_style_image():
    """确保梵高风格图存在"""
    if os.path.exists(STYLE_IMAGE_PATH) and os.path.getsize(STYLE_IMAGE_PATH) > 0:
        return True
    print("⚠️ 未检测到风格图，请手动下载或放置一张名为 vangogh.jpg 的图片到 static/style_images/ 目录。")
    return False

def process_single_image(st, index):
    """处理单张图片的逻辑"""
    input_filename = f"{index}.jpg"
    input_path = os.path.join(INPUT_DIR, input_filename)
    output_filename = f"{index}_vangogh.jpg"
    output_path = os.path.join(OUTPUT_DIR, output_filename)

    if not os.path.exists(input_path):
        print(f"❌ 错误: 找不到序号为 {index} 的图片 ({input_path})")
        # 尝试自动下载缺失的图片
        try:
            print(f"   正在尝试自动下载测试图片 {index}.jpg ...")
            url = f"https://picsum.photos/224/224?random={index}"
            requests.get(url, timeout=10)
            with open(input_path, 'wb') as f:
                f.write(requests.get(url).content)
            print("   下载成功！继续处理...")
        except:
            print("   下载失败，请确保图片存在。")
            return

    print(f"\n🎨 正在处理第 {index} 张图片...")
    print(f"   输入: {input_filename}")
    
    start_time = time.time()
    try:
        # === 模型推理核心 ===
        output_image, _ = st.transfer(input_path, STYLE_IMAGE_PATH)
        
        # 保存结果
        output_image.save(output_path)
        
        elapsed = time.time() - start_time
        print(f"✅ 处理完成！耗时: {elapsed:.2f}秒")
        print(f"💾 结果已保存: {output_path}")
        
    except Exception as e:
        print(f"❌ 处理出错: {e}")
        import traceback
        traceback.print_exc()

def main_interactive():
    # 1. 检查模型
    if not check_model_file():
        return

    # 2. 检查风格图
    if not ensure_style_image():
        # 如果代码下载失败，这里会提示，但不会强制退出，防止卡死
        pass
    
    # 3. 加载模型
    print("\n🚀 正在初始化 VGG19 模型，请稍候...")
    try:
        st = StyleTransfer(MODEL_PATH)
        print("✅ 模型加载成功！准备就绪。")
    except Exception as e:
        print(f"❌ 模型加载失败: {e}")
        return

    # 4. 进入交互循环
    print("\n" + "="*40)
    print(f"   风格迁移生成器")
    print("="*40)
    
    while True:
        user_input = input("\n👉 请输入图片序号 (例如 1, 2, 5)，输入 'q' 退出: ").strip()
        
        if user_input.lower() in ['q', 'quit', 'exit']:
            print("👋 再见！")
            break
            
        if not user_input.isdigit():
            print("⚠️ 请输入有效的数字序号。")
            continue
            
        index = int(user_input)
        process_single_image(st, index)

if __name__ == "__main__":
    main_interactive()