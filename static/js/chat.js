const questionInput =
    document.getElementById(
        "question"
    );


const sendButton =
    document.getElementById(
        "send-button"
    );


const chatContainer =
    document.getElementById(
        "chat-container"
    );


/* =====================================
   ENTER KEY
===================================== */

questionInput.addEventListener(
    "keydown",
    function (event) {

        if (
            event.key === "Enter"
            && !event.shiftKey
        ) {

            event.preventDefault();

            sendMessage();
        }
    }
);


/* =====================================
   SEND BUTTON
===================================== */

sendButton.addEventListener(
    "click",
    sendMessage
);


/* =====================================
   USER MESSAGE
===================================== */

function addUserMessage(
    message
) {

    const wrapper =
        document.createElement(
            "div"
        );

    wrapper.className =
        "message user";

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

    chatContainer.appendChild(
        wrapper
    );

    scrollToBottom();
}


/* =====================================
   ASSISTANT MESSAGE
===================================== */

function addAssistantMessage(
    answer,
    sources
) {

    const wrapper =
        document.createElement(
            "div"
        );

    wrapper.className =
        "message assistant";


    let sourceHtml = "";


    if (
        sources
        && sources.length > 0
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

                Source:
                ${escapeHtml(
            names.join(", ")
        )}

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

            </div>

        </div>
    `;


    chatContainer.appendChild(
        wrapper
    );

    scrollToBottom();
}


/* =====================================
   TYPING
===================================== */

function showTyping() {

    const wrapper =
        document.createElement(
            "div"
        );

    wrapper.id =
        "typing-indicator";

    wrapper.className =
        "message assistant";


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


    chatContainer.appendChild(
        wrapper
    );

    scrollToBottom();
}


/* =====================================
   REMOVE TYPING
===================================== */

function removeTyping() {

    const typing =
        document.getElementById(
            "typing-indicator"
        );

    if (typing) {

        typing.remove();
    }
}


/* =====================================
   SEND
===================================== */

async function sendMessage() {

    const question =
        questionInput.value.trim();


    if (!question) {

        return;
    }


    addUserMessage(
        question
    );


    questionInput.value = "";


    sendButton.disabled = true;


    showTyping();


    try {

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
                        question
                    })
                }
            );


        const data =
            await response.json();


        removeTyping();


        if (!response.ok) {

            addAssistantMessage(
                data.error ||
                "Something went wrong.",
                []
            );

            return;
        }


        addAssistantMessage(
            data.answer,
            data.sources || []
        );


    }

    catch (error) {

        console.error(
            error
        );


        removeTyping();


        addAssistantMessage(
            "Unable to connect to the server.",
            []
        );

    }

    finally {

        sendButton.disabled = false;

        questionInput.focus();
    }
}


/* =====================================
   FORMAT
===================================== */

function formatAnswer(
    answer
) {

    if (!answer) {

        return "No answer received.";
    }


    return escapeHtml(
        answer
    ).replace(
        /\n/g,
        "<br>"
    );
}


/* =====================================
   ESCAPE HTML
===================================== */

function escapeHtml(
    text
) {

    const div =
        document.createElement(
            "div"
        );

    div.textContent = text;

    return div.innerHTML;
}


/* =====================================
   SCROLL
===================================== */

function scrollToBottom() {

    chatContainer.scrollTop =
        chatContainer.scrollHeight;
}

const pdfFile =
    document.getElementById(
        "pdf-file"
    );

const uploadStatus =
    document.getElementById(
        "upload-status"
    );


pdfFile.addEventListener(
    "change",
    async function () {

        const file = pdfFile.files[0];

        if (!file) {
            return;
        }


        if (
            !file.name
                .toLowerCase()
                .endsWith(".pdf")
        ) {

            uploadStatus.textContent =
                "Please select a PDF file.";

            return;
        }


        uploadStatus.textContent =
            "Uploading and indexing...";


        const formData =
            new FormData();

        formData.append(
            "file",
            file
        );


        try {

            const response =
                await fetch(
                    "/documents/upload",
                    {
                        method: "POST",

                        body: formData
                    }
                );


            const data =
                await response.json();


            if (!response.ok) {

                uploadStatus.textContent =
                    data.error ||
                    "Upload failed.";

                return;
            }


            uploadStatus.textContent =
                `${data.filename} uploaded successfully. ${data.indexed_chunks} chunks indexed.`;

        }

        catch (error) {

            console.error(error);

            uploadStatus.textContent =
                "Unable to upload file.";

        }

    }
);