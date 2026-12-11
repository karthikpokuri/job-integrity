// =============================
// REPORT SEARCH & FILTER
// =============================

function filterReports() {
  const searchInput = document.getElementById("reportSearch");

  const riskFilter = document.getElementById("riskFilter");

  const reportCards = document.querySelectorAll(".report-card");

  const noReportsFound = document.getElementById("noReportsFound");

  if (!searchInput || !riskFilter) {
    return;
  }

  const searchText = searchInput.value.toLowerCase().trim();

  const selectedRisk = riskFilter.value.toLowerCase();

  let visibleCount = 0;

  reportCards.forEach(function (card) {
    const cardText = card.innerText.toLowerCase();

    const risk = card.dataset.risk || "";

    const matchesSearch = searchText === "" || cardText.includes(searchText);

    const matchesRisk = selectedRisk === "all" || risk.includes(selectedRisk);

    if (matchesSearch && matchesRisk) {
      card.style.display = "flex";

      visibleCount++;
    } else {
      card.style.display = "none";
    }
  });

  if (noReportsFound) {
    noReportsFound.style.display = visibleCount === 0 ? "block" : "none";
  }
}
// =============================
// CLEAR REPORT SEARCH
// =============================

function clearReportSearch() {
  const searchInput = document.getElementById("reportSearch");

  if (!searchInput) {
    return;
  }

  searchInput.value = "";

  filterReports();

  searchInput.focus();
}
