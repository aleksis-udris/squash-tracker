import { defineStore } from "pinia";
import { getJSON } from "../services/api";

export const useLiveStore = defineStore("live", {
  state: () => ({
    count: 0,
  }),
  actions: {
    async refreshCount() {
      try {
        const data = await getJSON("/api/matches/live");
        this.count = data.count ?? 0;
      } catch {
        // Badge is non-critical; keep the last known count and try again
        // on the next poll tick.
      }
    },
  },
});
