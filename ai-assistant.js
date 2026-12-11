document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("aiAssistantForm");
  const input = document.getElementById("aiMessage");
  const button = form ? form.querySelector('button[type="submit"]') : null;
  const chatBox = document.getElementById("aiChatBox");

  if (!form || !input || !button || !chatBox) {
    return;
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = input.value.trim();

    if (!message) {
      input.focus();
      return;
    }

    button.disabled = true;
    button.textContent = "Thinking...";

    addMessage(message, "user");

    input.value = "";

    const loadingMessage = addMessage("Thinking...", "assistant");

    try {
      const response = await fetch("/ai-assistant/api/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: message,
        }),
      });

      const data = await response.json();

      loadingMessage.remove();

      if (!response.ok) {
        addMessage(
          data.error || "Unable to get an AI response right now.",
          "assistant",
        );
        return;
      }

      addMessage(
        data.response || "I could not generate a response.",
        "assistant",
      );
    } catch (error) {
      console.error("AI Assistant Error:", error);

      loadingMessage.remove();

      addMessage("Connection error. Please try again.", "assistant");
    } finally {
      button.disabled = false;
      button.textContent = "Ask AI";
      input.disabled = false;
      input.focus();
    }
  });

  window.askQuickQuestion = function (question) {
    if (button.disabled) {
      return;
    }

    input.value = question;
    form.requestSubmit();
  };

  function addMessage(text, type) {
    const messageElement = document.createElement("div");

    messageElement.className = `ai-message ${type}`;

    messageElement.textContent = text;

    chatBox.appendChild(messageElement);

    chatBox.scrollTop = chatBox.scrollHeight;

    return messageElement;
  }
});
