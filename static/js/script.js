/* ================================================
   Recipe Builder - Global JavaScript
   ================================================ */

document.addEventListener('DOMContentLoaded', function () {

  // Auto-dismiss flash messages after 4 seconds
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
      if (bsAlert) {
        bsAlert.close();
      }
    }, 4000);
  });

  // Enable Bootstrap tooltips globally, if any are added later
  const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
  tooltipTriggerList.forEach(function (el) {
    new bootstrap.Tooltip(el);
  });

});
