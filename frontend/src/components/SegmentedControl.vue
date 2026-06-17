<template>
  <div class="segmented" role="tablist">
    <button
      v-for="opt in options"
      :key="opt.value"
      role="tab"
      type="button"
      :aria-selected="opt.value === modelValue"
      class="segment"
      :class="{ active: opt.value === modelValue }"
      @click="$emit('update:modelValue', opt.value)"
    >
      {{ opt.label }}
    </button>
  </div>
</template>

<script setup>
defineProps({
  modelValue: { type: String, required: true },
  options: { type: Array, required: true }, // [{ value, label }]
});
defineEmits(["update:modelValue"]);
</script>

<style scoped>
.segmented {
  display: inline-flex;
  border: 1px solid var(--md-outline-variant);
  border-radius: var(--shape-full);
  overflow: hidden;
  background: var(--md-surface-container-low);
}

.segment {
  background: transparent;
  border: none;
  color: var(--md-on-surface-variant);
  font-family: var(--font-display);
  font-size: 13px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  padding: 9px 22px;
  cursor: pointer;
  transition: background var(--motion-short) var(--motion-standard),
    color var(--motion-short) var(--motion-standard);
}

.segment + .segment {
  border-left: 1px solid var(--md-outline-variant);
}

.segment:hover:not(.active) {
  background: color-mix(in srgb, var(--md-on-surface) var(--state-hover), transparent);
}

.segment.active {
  background: var(--md-secondary-container);
  color: var(--md-on-secondary-container);
}
</style>
