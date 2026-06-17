// Small, framework-free date helpers, exposed as a composable so components
// can pull only what they need via destructuring.
export function useDateFormat() {
  function formatDateTime(iso) {
    if (!iso) return "Time TBC";
    const d = new Date(iso);
    if (Number.isNaN(d.getTime())) return "Time TBC";
    return d.toLocaleString(undefined, {
      weekday: "short",
      day: "numeric",
      month: "short",
      hour: "2-digit",
      minute: "2-digit",
    });
  }

  function formatTime(iso) {
    if (!iso) return "TBC";
    const d = new Date(iso);
    if (Number.isNaN(d.getTime())) return "TBC";
    return d.toLocaleTimeString(undefined, { hour: "2-digit", minute: "2-digit" });
  }

  function dayKey(iso) {
    if (!iso) return "Date TBC";
    const d = new Date(iso);
    if (Number.isNaN(d.getTime())) return "Date TBC";
    return d.toLocaleDateString(undefined, { weekday: "long", day: "numeric", month: "long" });
  }

  return { formatDateTime, formatTime, dayKey };
}
