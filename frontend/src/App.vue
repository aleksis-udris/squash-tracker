<template>
  <div class="app-shell">
    <AppNav />
    <router-view v-slot="{ Component }">
      <transition name="fade" mode="out-in">
        <component :is="Component" />
      </transition>
    </router-view>
    <AppFooter />
  </div>
</template>

<script setup>
import AppNav from "./components/AppNav.vue";
import AppFooter from "./components/AppFooter.vue";
</script>

<style>
.fade-enter-active,
.fade-leave-active {
  transition: opacity var(--motion-medium) var(--motion-standard);
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
