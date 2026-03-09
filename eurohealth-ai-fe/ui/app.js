/**
 * EuroHealth AI Helpdesk — Chat UI Logic (AI-FE Role)
 * Day 16 MVP: Send messages, display responses, handle errors.
 *
 * API endpoint is mocked for Day 16. Real integration starts Day 17.
 */

// Configuration
const API_ENDPOINT = "/api/query"; // Mock for Day 16
const MAX_INPUT_LENGTH = 2000;

// DOM Elements
const chatContainer = document.getElementById("chat-container");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const loadingOverlay = document.getElementById("loading-overlay");
const errorToast = document.getElementById("error-toast");
const errorMessage = document.getElementById("error-message");

// Send message on Enter key
userInput.addEventListener("keydown", function (e) {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

/**
 * Send user message and get AI response.
 */
async function sendMessage() {
  const query = userInput.value.trim();

  if (!query) return;
  if (query.length > MAX_INPUT_LENGTH) {
    showError("Message is too long. Maximum " + MAX_INPUT_LENGTH + " characters.");
    return;
  }

  // Add user message to chat
  addMessage(query, "user");
  userInput.value = "";

  // Disable input while processing
  setLoading(true);

  try {
    const response = await callAPI(query);
    addBotMessage(response);
  } catch (err) {
    showError("Failed to get a response. Please try again.");
    console.error("[Helpdesk] API error:", err);
  } finally {
    setLoading(false);
  }
}

/**
 * Call the backend API (mocked for Day 16).
 * @param {string} query - User's question.
 * @returns {Object} API response with answer, sources, policy info.
 */
async function callAPI(query) {
  // ── Day 16 Mock ──
  // Replace this with real fetch() call when backend is ready:
  //
  // const res = await fetch(API_ENDPOINT, {
  //   method: "POST",
  //   headers: { "Content-Type": "application/json" },
  //   body: JSON.stringify({ query, language: getLanguage() }),
  // });
  // if (!res.ok) throw new Error(`HTTP ${res.status}`);
  // return await res.json();

  await simulateDelay(800);

  const lowerQuery = query.toLowerCase();

  // Simulate policy enforcement
  if (lowerQuery.includes("salary") || lowerQuery.includes("compensation")) {
    return {
      answer:
        "I cannot provide salary or compensation information. Please contact HR directly at hr@eurohealth.eu.",
      sources: [],
      confidence: 0,
      policy_triggered: true,
      policy_action: "block",
    };
  }

  // Simulate knowledge base answers
  if (lowerQuery.includes("vpn")) {
    return {
      answer:
        "To connect to the VPN, use server address vpn.eurohealth.internal with IKEv2 connection type. Use your Active Directory credentials. If your password isn't working, reset it at https://password.eurohealth.internal.",
      sources: ["vpn-policy.md"],
      confidence: 0.89,
      policy_triggered: false,
      policy_action: "allow",
    };
  }

  if (lowerQuery.includes("password")) {
    return {
      answer:
        "To reset your password: Go to https://password.eurohealth.internal, enter your email, verify with 2FA, and create a new password. Requirements: minimum 12 characters, 1 uppercase, 1 lowercase, 1 number, 1 special character.",
      sources: ["password-reset.md"],
      confidence: 0.92,
      policy_triggered: false,
      policy_action: "allow",
    };
  }

  if (lowerQuery.includes("software") || lowerQuery.includes("install")) {
    return {
      answer:
        'Open Software Center from the Start menu, browse Applications, and click Install. Development tools (Docker, Python) require manager approval via ServiceNow. Typical approval time: 2-3 business days.',
      sources: ["software-installation.md"],
      confidence: 0.85,
      policy_triggered: false,
      policy_action: "allow",
    };
  }

  // Default: no relevant answer found
  return {
    answer:
      "I don't have specific information about that topic in my knowledge base. Please try rephrasing your question, or contact IT Support at it-support@eurohealth.eu.",
    sources: [],
    confidence: 0.2,
    policy_triggered: false,
    policy_action: "allow",
  };
}

/**
 * Add a user message to the chat.
 * @param {string} text - Message text.
 * @param {string} type - "user" or "bot".
 */
function addMessage(text, type) {
  const msg = document.createElement("div");
  msg.className = "message " + type + "-message";

  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = type === "user" ? "You" : "AI";

  const content = document.createElement("div");
  content.className = "message-content";
  content.innerHTML = "<p>" + escapeHtml(text) + "</p>";

  msg.appendChild(avatar);
  msg.appendChild(content);
  chatContainer.appendChild(msg);
  chatContainer.scrollTop = chatContainer.scrollHeight;
}

/**
 * Add a bot response message with metadata.
 * @param {Object} response - API response object.
 */
function addBotMessage(response) {
  const msg = document.createElement("div");
  msg.className = "message bot-message";

  if (response.policy_triggered) {
    msg.classList.add("policy-blocked");
  }

  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = "AI";

  const content = document.createElement("div");
  content.className = "message-content";

  let html = "<p>" + escapeHtml(response.answer) + "</p>";

  if (response.sources && response.sources.length > 0) {
    html += '<p style="font-size:0.8rem;color:#6b7280;margin-top:0.5rem;">Sources: ' +
      response.sources.join(", ") + "</p>";
  }

  // EU AI Act Art. 50: always disclose AI-generated content
  html += '<span class="message-meta">AI-generated response</span>';

  content.innerHTML = html;

  msg.appendChild(avatar);
  msg.appendChild(content);
  chatContainer.appendChild(msg);
  chatContainer.scrollTop = chatContainer.scrollHeight;
}

/**
 * Request human agent escalation.
 */
function requestHuman() {
  addMessage("I'd like to talk to a human agent, please.", "user");
  setTimeout(function () {
    addBotMessage({
      answer:
        "Connecting you with a human agent now. Please wait. A support specialist will be with you shortly.",
      sources: [],
      confidence: 1,
      policy_triggered: false,
      policy_action: "escalate",
    });
  }, 500);
}

/**
 * Get selected language.
 * @returns {string} Language code (en/de/cz).
 */
function getLanguage() {
  return document.getElementById("language-select").value;
}

/**
 * Show/hide loading state.
 * @param {boolean} isLoading
 */
function setLoading(isLoading) {
  loadingOverlay.hidden = !isLoading;
  sendBtn.disabled = isLoading;
  userInput.disabled = isLoading;
}

/**
 * Show error toast.
 * @param {string} message
 */
function showError(message) {
  errorMessage.textContent = message;
  errorToast.hidden = false;
  setTimeout(dismissError, 5000);
}

/**
 * Dismiss error toast.
 */
function dismissError() {
  errorToast.hidden = true;
}

/**
 * Escape HTML to prevent XSS.
 * @param {string} text
 * @returns {string} Escaped text.
 */
function escapeHtml(text) {
  var div = document.createElement("div");
  div.appendChild(document.createTextNode(text));
  return div.innerHTML;
}

/**
 * Simulate network delay for mock API.
 * @param {number} ms - Milliseconds to wait.
 * @returns {Promise}
 */
function simulateDelay(ms) {
  return new Promise(function (resolve) {
    setTimeout(resolve, ms);
  });
}
