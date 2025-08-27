// タイマーのカウントダウンロジック

let timer;
let remainingTime = 1500; // 初期値: 25分

// Fetch APIを使用してバックエンドと通信
async function callApi(endpoint, method = 'POST', body = null) {
    const response = await fetch(endpoint, {
        method: method,
        headers: { 'Content-Type': 'application/json' },
        body: body ? JSON.stringify(body) : null
    });
    return response.json();
}

async function startTimer() {
    if (timer) return;

    const duration = 1500; // 25分
    const result = await callApi('/api/start', 'POST', { duration });
    console.log(result);

    timer = setInterval(() => {
        if (remainingTime > 0) {
            remainingTime--;
            updateTimerDisplay();
        } else {
            clearInterval(timer);
            timer = null;
            alert("タイマーが終了しました！");
        }
    }, 1000);
}

async function stopTimer() {
    if (!timer) return;

    const result = await callApi('/api/stop', 'POST');
    console.log(result);

    clearInterval(timer);
    timer = null;
}

async function resetTimer() {
    const result = await callApi('/api/reset', 'POST');
    console.log(result);

    stopTimer();
    remainingTime = 1500;
    updateTimerDisplay();
}

function updateTimerDisplay() {
    const minutes = Math.floor(remainingTime / 60);
    const seconds = remainingTime % 60;
    document.getElementById("timer-display").textContent = `${minutes}:${seconds.toString().padStart(2, '0')}`;
}

document.getElementById("start-btn").addEventListener("click", startTimer);
document.getElementById("stop-btn").addEventListener("click", stopTimer);
document.getElementById("reset-btn").addEventListener("click", resetTimer);

updateTimerDisplay();
