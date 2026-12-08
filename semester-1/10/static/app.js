async function loadTodos() {
  const res = await fetch("/todos", { headers: authHeader() });   // 1. API 요청
  if (!res.ok) { showError(await res.json()); return; }           // 2. 실패 처리
  const todos = await res.json();                                 // 3. JSON 받기

  const list = document.getElementById("todo-list");
  list.innerHTML = "";
  for (const todo of todos) {                                     // 4. 화면에 그리기
    const li = document.createElement("li");
    li.textContent = todo.title;
    list.appendChild(li);
  }
}

document.getElementById("todo-form").addEventListener("submit", async (e) => {
  e.preventDefault();                               // 페이지 새로고침 막기
  const title = document.getElementById("title").value;

  const res = await fetch("/todos", {
    method: "POST",
    headers: { "Content-Type": "application/json", ...authHeader() },
    body: JSON.stringify({ title }),
  });

  if (!res.ok) { showError(await res.json()); return; }
  document.getElementById("title").value = "";
  loadTodos();                                      // 저장 후 목록 다시 불러오기
});

function showError(body) {
  document.getElementById("error").textContent = body.detail ?? "문제가 발생했습니다.";
}

async function login(username, password) {
  const res = await fetch("/login", {
    method: "POST",
    body: new URLSearchParams({ username, password }),   // 로그인은 폼 데이터로 보냄
  });
  if (!res.ok) { showError(await res.json()); return; }
  const data = await res.json();
  sessionStorage.setItem("token", data.access_token);    // 토큰 보관
  loadTodos();
}

function authHeader() {
  const token = sessionStorage.getItem("token");
  return token ? { Authorization: `Bearer ${token}` } : {};
}

loadTodos();
