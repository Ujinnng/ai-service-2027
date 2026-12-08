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
  let message = body.detail ?? "문제가 발생했습니다.";
  if (Array.isArray(body.detail)) {                     // 422 검증 오류는 detail이 배열이에요
    message = body.detail.map((d) => d.msg).join(", ");
  }
  document.getElementById("error").textContent = message;
}

async function login(username, password) {
  const res = await fetch("/login", {
    method: "POST",
    body: new URLSearchParams({ username, password }),   // 로그인은 폼 데이터로 보냄
  });
  if (!res.ok) { showError(await res.json()); return; }
  const data = await res.json();
  sessionStorage.setItem("token", data.access_token);    // 토큰 보관
  document.getElementById("error").textContent = "";
  loadTodos();
}

document.getElementById("login-form").addEventListener("submit", (e) => {
  e.preventDefault();
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;
  login(username, password);                              // 로그인 버튼을 누르면 login() 호출
});

function authHeader() {
  const token = sessionStorage.getItem("token");
  return token ? { Authorization: `Bearer ${token}` } : {};
}

if (sessionStorage.getItem("token")) loadTodos();         // 토큰이 있을 때만 목록 불러오기
