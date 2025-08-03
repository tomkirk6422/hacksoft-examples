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

const categories = [
  "Fiction",
  "Non-fiction",
  "Science",
  "Fantasy",
  "Biography",
];

const form = {
  category: "",
  name: "",
  description: "",
};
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
