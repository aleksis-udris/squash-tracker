<template>
  <nav class="nav">
    <div class="wrap nav-inner">
      <router-link to="/" class="brand">
        <TMark class="brand-mark" />
        <span>THE&nbsp;T</span>
      </router-link>

      <ul class="nav-links">
        <li v-for="item in items" :key="item.to">
          <router-link :to="item.to" class="nav-link" active-class="active">
            <span v-if="item.live" class="live-dot" :class="{ pulsing: liveStore.count > 0 }"></span>
            {{ item.label }}
            <template v-if="item.live && liveStore.count > 0"> ({{ liveStore.count }})</template>
          </router-link>
        </li>
      </ul>
    </div>
  </nav>
</template>

<script setup>
import TMark from "./TMark.vue";
import { useLiveStore } from "../stores/liveStore";
import { usePolling } from "../composables/usePolling";

const liveStore = useLiveStore();

const items = [
  { to: "/", label: "Home" },
  { to: "/rankings", label: "Rankings" },
  { to: "/sweden", label: "Sweden" },
  { to: "/live", label: "Live", live: true },
];

// Nav badge polls independently of the Live page so the count stays fresh
// even while browsing other sections.
usePolling(() => liveStore.refreshCount(), 30000);
</script>

<style scoped>
.nav {
  position: sticky;
  top: 0;
  z-index: 20;
  background: color-mix(in srgb, var(--md-surface-container-lowest) 90%, transparent);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--md-outline-variant);
}

.nav-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 64px;
}

.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  font-family: var(--font-display);
  font-size: 20px;
  letter-spacing: 0.06em;
  color: var(--md-on-surface);
}

.brand-mark {
  width: 26px;
  height: 26px;
  color: var(--md-primary);
}

.nav-links {
  display: flex;
  gap: 4px;
  list-style: none;
  margin: 0;
  padding: 0;
}

.nav-link {
  position: relative;
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 16px;
  font-family: var(--font-display);
  font-size: 13px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--md-on-surface-variant);
  border-radius: var(--shape-full);
  transition: color var(--motion-short) var(--motion-standard),
    background var(--motion-short) var(--motion-standard);
}

.nav-link:hover {
  color: var(--md-on-surface);
  background: color-mix(in srgb, var(--md-on-surface) var(--state-hover), transparent);
}

.nav-link.active {
  color: var(--md-primary);
  background: var(--md-primary-container);
}

@media (max-width: 620px) {
  .brand span {
    display: none;
  }
  .nav-link {
    padding: 10px 12px;
    font-size: 11px;
  }
}
</style>
