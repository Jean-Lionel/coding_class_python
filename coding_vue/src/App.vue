<template>
  <div>
    <ul>
      <li v-for="post in posts" :key="post.id">
        {{ post.title }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import axios from "axios";
import { onMounted, ref } from "vue";

const posts = ref([]);
onMounted(() => {
  console.log("component is mounted");
  gePosts();
});

const gePosts = async () => {
  const x = await axios.get("https://jsonplaceholder.typicode.com/posts");
  posts.value = x.data;
};
</script>

<style>
li {
  margin: 10px;
  padding: 10px;
  border: 1px solid #ccc;
  text-decoration: none;
  list-style-type: none;
}
li:hover {
  cursor: pointer;
}
li:active {
  background-color: #ccc;
}
li:focus {
  background-color: #ccc;
}
</style>
