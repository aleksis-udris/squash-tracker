<template>
  <span class="badge" :class="source">
    <span v-if="source === 'live'">● Live data</span>
    <span v-else>● Demo data</span>
  </span>
</template>

<script setup>
defineProps({
  source: { type: String, default: "mock" },
});
</script>

<style scoped>
.badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  padding: 5px 10px;
  border-radius: var(--shape-full);
  border: 1px solid var(--md-outline-variant);
  color: var(--md-on-surface-variant);
  background: var(--md-surface-container-low);
}

.badge.mock {
  border-color: color-mix(in srgb, var(--md-tertiary) 45%, transparent);
  color: var(--md-tertiary);
}

.badge.live {
  border-color: color-mix(in srgb, var(--md-error) 50%, transparent);
  color: var(--md-error);
}
</style>
