const BASE = "http://127.0.0.1:8000";

async function api(path, method="GET", body=null) {
  const res = await fetch(BASE + path, {
    method,
    headers: {"Content-Type": "application/json"},
    body: body ? JSON.stringify(body) : null
  });

  try {
    return await res.json();
  } catch {
    return await res.text();
  }
}

async function createQuestion() {
  const data = {
    title: q_title.value,
    description: q_desc.value,
    options: q_options.value.split(","),
    answer: q_answer.value,
    concept: q_concept.value,
    difficulty: q_diff.value,
    marks: 5
  };

  const res = await api("/questions/", "POST", data);
  alert(JSON.stringify(res));
}

async function generateAI() {
  const res = await api("/ai/generate", "POST", {
    concept: ai_concept.value,
    difficulty: ai_diff.value
  });

  ai_output.innerText =
    res.title + "\n\n" + res.description + "\n\n" + res.options;
}

async function getAnalytics() {
  const res = await api("/analytics/student/" + analyticsStudentId.value);
  analyticsOutput.innerText = JSON.stringify(res, null, 2);
}