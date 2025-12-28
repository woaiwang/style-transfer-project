<template>
  <div class="image-uploader">
    <h2>上传图片进行风格迁移</h2>
    <input type="file" @change="onFileChange" accept="image/*" />
    <button @click="uploadImage" :disabled="!selectedFile">上传</button>
    <div v-if="imageUrl">
      <h3>预览:</h3>
      <img :src="imageUrl" alt="Image Preview" />
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      selectedFile: null,
      imageUrl: null,
    };
  },
  methods: {
    onFileChange(event) {
      const file = event.target.files[0];
      if (file) {
        this.selectedFile = file;
        this.imageUrl = URL.createObjectURL(file);
      }
    },
    async uploadImage() {
      const formData = new FormData();
      formData.append('image', this.selectedFile);

      try {
        const response = await fetch('http://localhost:5000/upload', {
          method: 'POST',
          body: formData,
        });
        if (response.ok) {
          const result = await response.json();
          alert('上传成功，生成的图像可在结果展示中查看。');
        } else {
          alert('上传失败，请重试。');
        }
      } catch (error) {
        console.error('Error uploading image:', error);
        alert('上传过程中发生错误，请重试。');
      }
    },
  },
};
</script>

<style scoped>
.image-uploader {
  display: flex;
  flex-direction: column;
  align-items: center;
}
.image-uploader input {
  margin-bottom: 10px;
}
.image-uploader img {
  max-width: 100%;
  height: auto;
}
</style>