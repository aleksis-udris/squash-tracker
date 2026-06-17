import { onMounted, onUnmounted } from "vue";

/**
 * Runs `callback` immediately, then again every `intervalMs`, and clears
 * the interval automatically when the owning component unmounts.
 */
export function usePolling(callback, intervalMs) {
  let timer = null;

  onMounted(() => {
    callback();
    timer = setInterval(callback, intervalMs);
  });

  onUnmounted(() => {
    if (timer) clearInterval(timer);
  });
}
