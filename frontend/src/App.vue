<template>
  <div id="app">
    <h1>风格迁移应用</h1>
    <ImageUploader @image-uploaded="handleImageUpload" />
    <ResultViewer v-if="resultImage" :image="resultImage" />
  </div>
</template>

<script>
import ImageUploader from './components/ImageUploader.vue';
import ResultViewer from './components/ResultViewer.vue';

export default {
  name: 'App',
  components: {
    ImageUploader,
    ResultViewer
  },
  data() {
    return {
      resultImage: null
    };
  },
  methods: {
    handleImageUpload(image) {
      this.resultImage = image;
    }
  }
};
</script>

<style>
#app {
  text-align: center;
  margin-top: 20px;
}
</style>