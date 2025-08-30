<template>
  <div class="container">
    <form class="form" @submit.prevent="handleSubmit">
      <label> name </label>
      <input class="input" v-model="form.name" type="text" />
      <label> description</label>
      <input class="input" v-model="form.description" type="text" />
    </form>
  </div>
</template>

<script setup>
import { ref } from "vue";



const form = ref({
  category: "",
  name: "",
  description: "",
});

const fetchTags = async() => {
  try {
    const response = await fetch('http://localhost:8000/api/tags/');
    

  

  }
}
</script>

<style scoped>
.container {
  width: 100%;
  height: 100%;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
}

.form {
  display: flex;
  flex-direction: column;
}

.input {
  margin: 0 0 10px 0;
}
</style>
