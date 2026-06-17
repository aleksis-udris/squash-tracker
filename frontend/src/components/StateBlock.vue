<template>
  <div class="state-block">
    <strong>{{ title }}</strong>
    <slot></slot>
  </div>
</template>

<script setup>
defineProps({
  title: { type: String, required: true },
});
</script>
