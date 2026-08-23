// ==================================================
// ELEMENTS
// ==================================================

const questionInput = document.getElementById("question");
const sendButton = document.getElementById("send-button");
const chatContainer = document.getElementById("chat-container");
const modelSelect = document.getElementById("model-select");

const pdfFile = document.getElementById("pdf-file");
const uploadStatus = document.getElementById("upload-status");


// ==================================================
// CHECK ELEMENTS
// ==================================================

console.log("Chat JS loaded");

console.log("questionInput:", questionInput);
console.log("sendButton:", sendButton);
console.log("chatContainer:", chatContainer);
console.log("modelSelect:", modelSelect);
console.log("pdfFile:", pdfFile);


// ==================================================
// SEND BUTTON
// ==================================================

if (sendButton) {
    sendButton.addEventListener(
        "click",
        function () {

            console.log("Send button clicked");

            sendMessage();
        }
    );
}


// ==================================================
// ENTER KEY
// ==================================================

if (questionInput) {

    questionInput.addEventListener(
        "keydown",
        function (event) {
            if (event.key === "Enter") {
                event.preventDefault();
                console.log("Enter pressed");
                sendMessage();
            }
        }
    );
}


// ==================================================
// SEND MESSAGE
// ==================================================

async function sendMessage() {
    console.log("sendMessage() started");

    if (!questionInput) {
        console.error("Question input not found");
        return;
    }

    const question =questionInput.value.trim();

    if (!question) {
        console.log("Question is empty");
        return;
    }


    // ----------------------------------------------
    // Get selected model
    // ----------------------------------------------

    let selectedModel = "qwen";

    if (modelSelect) {
        selectedModel = modelSelect.value;
    }

    console.log("Question:",question);
    console.log("Selected model:", selectedModel);


    // ----------------------------------------------
    // Display user message
    // ----------------------------------------------

    addUserMessage(question);
    questionInput.value = "";

    if (sendButton) {
        sendButton.disabled = true;
    }
    showTyping();

    try {
        console.log("Sending POST /chat...");

        const response =
            await fetch(
                "/chat",
                {
                    method: "POST",
                    headers: {
                        "Content-Type":
                            "application/json"
                    },
                    body: JSON.stringify({
                        question:question,
                        model:selectedModel
                    })
                }
            );


        console.log("Response status:",response.status);
        const data =await response.json();
        console.log("Response data:",data);
        removeTyping();

        if (!response.ok) {
            addAssistantMessage(data.error ||"Something went wrong.",[],null);
            return;
        }

        addAssistantMessage(
            data.answer,
            data.sources || [],
            data.model
        );

    }

    catch (error) {
        console.error("CHAT ERROR:",error);
        removeTyping();
        addAssistantMessage("Unable to connect to the server.",[], null);
    }

    finally {
        if (sendButton) {
            sendButton.disabled = false;
        }

        if (questionInput) {
            questionInput.focus();
        }

    }
}


// ==================================================
// PDF UPLOAD
// ==================================================

if (pdfFile) {
    pdfFile.addEventListener("change",uploadPDF);
}


async function uploadPDF() {
    const file = pdfFile.files[0];
    if (!file) {
        return;
    }

    if (
        !file.name
            .toLowerCase()
            .endsWith(".pdf")
    ) {
        uploadStatus.textContent ="Please select a PDF file.";
        return;
    }

    uploadStatus.textContent ="Uploading and indexing...";
    const formData =new FormData();
    
    formData.append("file",file);
    try {
        console.log("Uploading:",file.name);
        const response =
            await fetch(
                "/documents/upload",
                {
                    method: "POST",
                    body: formData

                }
            );

        const data = await response.json();
        console.log("Upload response:",data);

        if (!response.ok) {
            uploadStatus.textContent = data.error || "Upload failed.";
            return;
        }

        uploadStatus.textContent =
            `${data.filename} uploaded successfully. ${data.indexed_chunks} chunks indexed.`;
    }

    catch (error) {
        console.error("UPLOAD ERROR:",error);
        uploadStatus.textContent ="Unable to upload file.";
    }
}


// ==================================================
// USER MESSAGE
// ==================================================

function addUserMessage(message) {

    const wrapper =document.createElement("div");
    wrapper.className ="message user";

    wrapper.innerHTML = `
        <div class="avatar">
            You
        </div>
        <div class="message-content">
            <div class="message-name">
                You
            </div>
            <div class="bubble">
                ${escapeHtml(message)}
            </div>
        </div>
    `;
    chatContainer.appendChild(wrapper);
    scrollToBottom();
}


// ==================================================
// ASSISTANT MESSAGE
// ==================================================

function addAssistantMessage(answer,sources, model) {

    const wrapper =document.createElement("div");
    wrapper.className ="message assistant";

    let sourceHtml = "";
    if (
        sources &&
        sources.length > 0
    ) {

        const names =
            sources
                .map(
                    source =>
                        source.source
                )
                .filter(
                    (
                        value,
                        index,
                        array
                    ) =>
                        array.indexOf(
                            value
                        ) === index
                );

        sourceHtml = `
            <div class="sources">
                Source:${escapeHtml(names.join(", "))}
            </div>
        `;
    }

    let modelHtml = "";
    if (model) {
        modelHtml = `
            <div class="sources">
                Model:${escapeHtml(model)}
            </div>
        `;
    }

    wrapper.innerHTML = `
        <div class="avatar">
            AI
        </div>
        <div class="message-content">
            <div class="message-name">
                Salary Assistant
            </div>
            <div class="bubble">
                ${formatAnswer(answer)}
                ${sourceHtml}
                ${modelHtml}
            </div>
        </div>
    `;
    chatContainer.appendChild(wrapper);
    scrollToBottom();
}


// ==================================================
// TYPING
// ==================================================

function showTyping() {

    const wrapper =document.createElement("div");
    wrapper.id ="typing-indicator";
    wrapper.className ="message assistant";
    wrapper.innerHTML = `
        <div class="avatar">
            AI
        </div>
        <div class="message-content">
            <div class="message-name">
                Salary Assistant
            </div>
            <div class="bubble typing">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>

    `;
    chatContainer.appendChild(wrapper);
    scrollToBottom();
}


// ==================================================
// REMOVE TYPING
// ==================================================

function removeTyping() {
    const typing = document.getElementById("typing-indicator");
    if (typing) {
        typing.remove();
    }
}


// ==================================================
// FORMAT ANSWER
// ==================================================

function formatAnswer(answer) {
    if (!answer) {
        return "No answer received.";
    }
    return escapeHtml(answer).replace(/\n/g,"<br>");
}


// ==================================================
// ESCAPE HTML
// ==================================================

function escapeHtml(text) {
    const div =document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

// ==================================================
// SCROLL
// ==================================================

function scrollToBottom() {
    if (!chatContainer) {
        return;
    }

    chatContainer.scrollTop =
        chatContainer.scrollHeight;
}