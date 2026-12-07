const API_BASE =
  window.location.protocol === "file:" ||
  ((window.location.hostname === "localhost" || window.location.hostname === "127.0.0.1") &&
    window.location.port !== "8000")
    ? "http://localhost:8000"
    : "";

const targetButtons = document.querySelectorAll(".target-btn");
const inputText = document.getElementById("inputText");
const outputText = document.getElementById("outputText");
const convertBtn = document.getElementById("convertBtn");
const convertBtnLabel = convertBtn.querySelector(".btn-label");
const copyBtn = document.getElementById("copyBtn");
const statusMessage = document.getElementById("statusMessage");
const copyFeedback = document.getElementById("copyFeedback");

let copyTimerId = null;

function setStatusError(message) {
  if (!message) {
    statusMessage.textContent = "";
    statusMessage.hidden = true;
    return;
  }
  statusMessage.textContent = message;
  statusMessage.hidden = false;
}

function setLoading(isLoading) {
  convertBtn.disabled = isLoading;
  convertBtn.classList.toggle("is-loading", isLoading);
  convertBtnLabel.textContent = isLoading ? "변환 중..." : "변환하기";
}

function selectTarget(selectedButton) {
  targetButtons.forEach((button) => {
    const isSelected = button === selectedButton;
    button.classList.toggle("active", isSelected);
    button.setAttribute("aria-pressed", String(isSelected));
  });
}

function getSelectedTarget() {
  return document.querySelector(".target-btn.active")?.dataset.target || "";
}

async function convertTone() {
  const text = inputText.value.trim();
  const target = getSelectedTarget();

  if (!text || !target) {
    setStatusError("전달할 내용을 입력하고 수신 대상을 선택해 주세요.");
    inputText.focus();
    return;
  }

  setStatusError("");
  copyFeedback.textContent = "";
  setLoading(true);

  try {
    const response = await fetch(`${API_BASE}/api/convert`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, target_audience: target }),
    });

    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
      throw new Error(data.detail || "변환 요청 처리 중 오류가 발생했습니다.");
    }

    outputText.value = data.converted_text || "";
    copyBtn.disabled = !outputText.value;
  } catch (error) {
    setStatusError(
      error.message || "변환 중 오류가 발생했습니다. 잠시 후 다시 시도해 주세요."
    );
  } finally {
    setLoading(false);
  }
}

async function copyResult() {
  const resultText = outputText.value;
  if (!resultText) {
    return;
  }

  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(resultText);
    } else {
      outputText.select();
      document.execCommand("copy");
      window.getSelection()?.removeAllRanges();
    }

    copyFeedback.textContent = "클립보드에 복사되었습니다.";
    if (copyTimerId) {
      clearTimeout(copyTimerId);
    }
    copyTimerId = setTimeout(() => {
      copyFeedback.textContent = "";
    }, 2000);
  } catch {
    setStatusError("클립보드 복사에 실패했습니다. 결과 텍스트를 직접 복사해 주세요.");
  }
}

targetButtons.forEach((button) => {
  button.addEventListener("click", () => {
    selectTarget(button);
    setStatusError("");
  });
});

convertBtn.addEventListener("click", convertTone);
copyBtn.addEventListener("click", copyResult);

inputText.addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key === "Enter") {
    event.preventDefault();
    convertTone();
  }
});
