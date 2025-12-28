<template>
  <div class="result-viewer">
    <h2>风格迁移结果</h2>
    <div v-if="resultImage">
      <img :src="resultImage" alt="风格迁移结果" />
    </div>
    <div v-else>
      <p>请上传一张图片以查看结果。</p>
    </div>
  </div>
</template>

<script>
export default {
  props: {
    resultImage: {
      type: String,
      default: null
    }
  }
}
</script>

<style scoped>
.result-viewer {
  text-align: center;
  margin-top: 20px;
}

.result-viewer img {
  max-width: 100%;
  height: auto;
  border: 1px solid #ccc;
  border-radius: 8px;
}
</style>