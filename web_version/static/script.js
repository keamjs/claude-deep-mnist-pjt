// Canvas drawing + prediction request logic for the digit recognizer page.

const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
const resultEl = document.getElementById("result");
const probBarsEl = document.getElementById("probBars");

const BRUSH_WIDTH = 16;

let drawing = false;
let lastX = null;
let lastY = null;

function resetCanvas() {
    ctx.fillStyle = "black";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    ctx.strokeStyle = "white";
    ctx.lineWidth = BRUSH_WIDTH;
}

function getPos(event) {
    const rect = canvas.getBoundingClientRect();
    const point = event.touches ? event.touches[0] : event;
    return {
        x: (point.clientX - rect.left) * (canvas.width / rect.width),
        y: (point.clientY - rect.top) * (canvas.height / rect.height),
    };
}

function startDraw(event) {
    event.preventDefault();
    drawing = true;
    const pos = getPos(event);
    lastX = pos.x;
    lastY = pos.y;
}

function draw(event) {
    if (!drawing) return;
    event.preventDefault();
    const pos = getPos(event);
    ctx.beginPath();
    ctx.moveTo(lastX, lastY);
    ctx.lineTo(pos.x, pos.y);
    ctx.stroke();
    lastX = pos.x;
    lastY = pos.y;
}

function stopDraw() {
    drawing = false;
    lastX = null;
    lastY = null;
}

canvas.addEventListener("mousedown", startDraw);
canvas.addEventListener("mousemove", draw);
window.addEventListener("mouseup", stopDraw);

canvas.addEventListener("touchstart", startDraw);
canvas.addEventListener("touchmove", draw);
canvas.addEventListener("touchend", stopDraw);

document.getElementById("clearBtn").addEventListener("click", () => {
    resetCanvas();
    resultEl.textContent = "Draw a digit (0-9)";
    probBarsEl.innerHTML = "";
});

function renderProbabilities(probabilities, predictedDigit) {
    probBarsEl.innerHTML = "";
    probabilities.forEach((value, digit) => {
        const col = document.createElement("div");
        col.className = "prob-col" + (digit === predictedDigit ? " is-max" : "");
        col.title = `${digit}: ${value.toFixed(1)}%`;

        const valueLabel = document.createElement("span");
        valueLabel.className = "prob-value";
        valueLabel.textContent = `${value.toFixed(0)}%`;

        const bar = document.createElement("div");
        bar.className = "prob-bar";
        bar.style.height = `${Math.max(value, 1)}%`;

        const label = document.createElement("span");
        label.className = "prob-label";
        label.textContent = digit;

        col.append(valueLabel, bar, label);
        probBarsEl.appendChild(col);
    });
}

document.getElementById("predictBtn").addEventListener("click", async () => {
    resultEl.textContent = "Predicting...";
    const dataUrl = canvas.toDataURL("image/png");

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ image: dataUrl }),
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();
        resultEl.textContent = `Prediction: ${data.digit} (${data.confidence.toFixed(1)}% confidence)`;
        renderProbabilities(data.probabilities, data.digit);
    } catch (err) {
        resultEl.textContent = `Error: ${err.message}`;
    }
});

resetCanvas();
