/* The full pattern every fetch request follows
const fetchData = async () => {
  try {
    const response = await fetch("https://api.example.com/data");

    if (!response.ok) {
      throw new Error(`HTTP error: ${response.status}`);
    }

    const data = await response.json(); // parse JSON body
    console.log(data);

  } catch (err) {
    console.error("Fetch failed:", err.message);
  }
};

fetchData();*/ 

// Simulated fetch: returns same structure as a live API call
const simulatedFetch = async (endpoint) => {
  const db = {
    "/api/members": [
      { id: 1, name: "Brian Otieno",   city: "Nairobi",  protocol: "Phase 1" },
      { id: 2, name: "Wanjiku Muthoni",city: "Mombasa",  protocol: "Phase 2" },
      { id: 3, name: "Kamau Njoroge",  city: "Kisumu",   protocol: "Phase 1" },
      { id: 4, name: "Aisha Waweru",   city: "Nakuru",   protocol: "Phase 3" },
    ],
    "/api/stats": {
      totalMembers: 4,
      avgSteps: 10240,
      avgSleep: 7.3,
      goalHitRate: 0.68
    }
  };
  const data = db[endpoint];
  if (!data) throw new Error(`404: ${endpoint} not found`);
  return { ok: true, status: 200, json: async () => data };
};

// --- Use it exactly like fetch ---
const loadMembers = async () => {
  try {
    const response = await simulatedFetch("/api/members");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const members = await response.json();

    console.log(`Loaded ${members.length} members:\n`);
    members.forEach(m => {
      console.log(`  [${m.id}] ${m.name} | ${m.city} | ${m.protocol}`);
    });
  } catch (err) {
    console.log("Error:", err.message);
  }
};

const loadStats = async () => {
  try {
    const response = await simulatedFetch("/api/stats");
    const stats = await response.json();
    console.log("\nSMP Stats:");
    console.log(`  Members:      ${stats.totalMembers}`);
    console.log(`  Avg steps:    ${stats.avgSteps.toLocaleString()}`);
    console.log(`  Avg sleep:    ${stats.avgSleep}h`);
    console.log(`  Goal hit rate:${(stats.goalHitRate * 100).toFixed(0)}%`);
  } catch (err) {
    console.log("Error:", err.message);
  }
};

// Run both
await loadMembers();
await loadStats();

// Simulated POST: mirrors fetch with method + body + headers
const simulatedPost = async (endpoint, payload) => {
  console.log(`POST ${endpoint}`);
  console.log("Payload sent:", JSON.stringify(payload, null, 2));
  // Server processes and responds
  const response = {
    success: true,
    memberId: Math.floor(Math.random() * 9000) + 1000,
    receivedAt: new Date().toISOString(),
    message: `Check-in for ${payload.name} recorded.`
  };
  return { ok: true, status: 201, json: async () => response };
};

// POST a daily check-in
const submitCheckIn = async (checkIn) => {
  try {
    const response = await simulatedPost("/api/checkin", checkIn);

    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const result = await response.json();

    console.log("\nServer response:");
    console.log(`  Success:   ${result.success}`);
    console.log(`  Member ID: ${result.memberId}`);
    console.log(`  Message:   ${result.message}`);
    console.log(`  Timestamp: ${result.receivedAt}`);
  } catch (err) {
    console.log("Error:", err.message);
  }
};

// What the fetch call looks like (VS Code)
/*
const response = await fetch("https://api.smp.com/checkin", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(checkIn)
});
*/

// Submit a check-in
const todayCheckIn = {
  name:  "Brian Otieno",
  date:  "2026-07-15",
  sleep: 7.5,
  water: 9,
  steps: 11240
};

await submitCheckIn(todayCheckIn);



