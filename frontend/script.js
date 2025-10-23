// כתובת השרת: ניתן לשנות ביצירת סביבות שונות
const API_BASE = (localStorage.getItem("api_base") || "http://localhost:8000");

function $(id) { return document.getElementById(id); }

// --- חיפוש גנים ---
$("searchGenesBtn").addEventListener("click", async () => {
  const q = $("geneQuery").value.trim();
  const url = `${API_BASE}/api/genes?q=${encodeURIComponent(q)}`;
  const res = await fetch(url);
  const genes = await res.json();
  $("genesList").innerHTML = genes.map(g => `
    <li><strong>${g.symbol}</strong> — ${g.description} <em>(${g.species}, ${g.length_bp}bp)</em></li>
  `).join("");
});

// --- ניתוח רצף ---
$("analyzeBtn").addEventListener("click", async () => {
  const sequence = $("sequence").value.trim();
  const res = await fetch(`${API_BASE}/api/analyze`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ sequence })
  });
  const text = await res.text(); // קולט גם שגיאות JSON
  try {
    const data = JSON.parse(text);
    $("analysisResult").textContent = JSON.stringify(data, null, 2);
  } catch {
    $("analysisResult").textContent = text;
  }
});

// --- Jobs ---
$("createJobBtn").addEventListener("click", async () => {
  const name = $("jobName").value.trim();
  const sequence = $("jobSequence").value.trim();
  const res = await fetch(`${API_BASE}/api/jobs`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ name, sequence })
  });
  const data = await res.json();
  alert(`נוצרה עבודה: ${data.job_id} (${data.status})`);
  await refreshJobs();
});

$("refreshJobsBtn").addEventListener("click", refreshJobs);

async function refreshJobs() {
  const res = await fetch(`${API_BASE}/api/jobs`);
  const jobs = await res.json();
  $("jobsList").innerHTML = jobs.map(j => `
    <li>
      <strong>${j.job_id}</strong> – ${j.name} | אורך רצף: ${j.sequence_len} | סטטוס: ${j.status}
    </li>
  `).join("");
}
