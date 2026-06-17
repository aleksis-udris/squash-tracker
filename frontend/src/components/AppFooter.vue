<template>
  <footer class="footer">
    <span>Frontend (Vue 3) and backend (FastAPI) run as separate services · Data via the Sportradar Squash API</span>
    <span>Demo data is shown automatically whenever a live API key isn't configured.</span>
  </footer>
</template>

<script setup></script>

<style scoped>
.footer {
  border-top: 1px solid var(--md-outline-variant);
  padding: 24px 0;
  color: var(--md-on-surface-variant);
  font-size: 12px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
  max-width: var(--max-width);
  margin: 0 auto;
  width: 100%;
  padding-left: 24px;
  padding-right: 24px;
}
</style>
