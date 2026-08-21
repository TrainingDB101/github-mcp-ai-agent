const ownerInput = document.getElementById("owner");
const repoInput = document.getElementById("repo");

const queryInput = document.getElementById("query");
const askButton = document.getElementById("askButton");

const messagesContainer =
    document.getElementById("messages");

const backendStatus =
    document.getElementById("backendStatus");

const conversationStatus =
    document.getElementById("conversationStatus");

const clearChatButton =
    document.getElementById("clearChat");

const executionNodes =
    document.querySelectorAll(".execution-node");


let conversationHistory = [];


const executionOrder = [
    "User Question",
    "Gemini",
    "LangGraph",
    "MCP Client",
    "MCP Server",
    "GitHub API",
    "Tool Result",
];


function resetExecution() {

    executionNodes.forEach((node) => {

        node.classList.remove(
            "running",
            "completed",
            "error"
        );

        node.classList.add(
            "waiting"
        );

        const status =
            node.querySelector("span");

        if (status) {
            status.textContent = "Waiting";
        }
    });
}


function updateExecutionNode(
    name,
    status,
    detail = ""
) {

    const node =
        document.querySelector(
            `.execution-node[data-node="${name}"]`
        );

    if (!node) {
        return;
    }

    node.classList.remove(
        "waiting",
        "running",
        "completed",
        "error"
    );

    node.classList.add(status);

    const statusElement =
        node.querySelector("span");

    if (statusElement) {

        if (status === "running") {
            statusElement.textContent = "Running";
        }
        else if (status === "completed") {
            statusElement.textContent = "Completed";
        }
        else if (status === "error") {
            statusElement.textContent = "Error";
        }
        else {
            statusElement.textContent = "Waiting";
        }
    }

    if (detail) {
        node.title = detail;
    }
}


async function animateExecution() {

    resetExecution();

    for (const name of executionOrder) {

        updateExecutionNode(
            name,
            "running"
        );

        await new Promise(
            (resolve) =>
                setTimeout(resolve, 250)
        );

        updateExecutionNode(
            name,
            "completed"
        );
    }
}


function applyServerExecution(
    steps
) {

    if (!Array.isArray(steps)) {
        return;
    }

    steps.forEach((step) => {

        updateExecutionNode(
            step.name,
            step.status,
            step.detail
        );

    });

    updateExecutionNode(
        "Tool Result",
        "completed",
        "Agent response returned."
    );
}


function addMessage(
    role,
    content
) {

    const emptyState =
        messagesContainer.querySelector(
            ".empty-state"
        );

    if (emptyState) {
        emptyState.remove();
    }


    const wrapper =
        document.createElement("div");

    wrapper.className =
        `message ${role}`;


    const label =
        document.createElement("div");

    label.className =
        "message-label";

    label.textContent =
        role === "user"
            ? "You"
            : "GitHub MCP Agent";


    const bubble =
        document.createElement("div");

    bubble.className =
        "message-bubble";

    bubble.textContent =
        content;


    wrapper.appendChild(label);
    wrapper.appendChild(bubble);

    messagesContainer.appendChild(wrapper);

    messagesContainer.scrollTop =
        messagesContainer.scrollHeight;
}


function setLoading(
    loading
) {

    askButton.disabled =
        loading;

    queryInput.disabled =
        loading;

    ownerInput.disabled =
        loading;

    repoInput.disabled =
        loading;


    if (loading) {

        askButton.textContent =
            "Thinking...";

        conversationStatus.textContent =
            "Processing";

        conversationStatus.classList.add(
            "processing"
        );

    }
    else {

        askButton.textContent =
            "Ask";

        conversationStatus.textContent =
            "Ready";

        conversationStatus.classList.remove(
            "processing"
        );
    }
}


async function checkBackend() {

    try {

        const response =
            await fetch(
                "/api/health"
            );

        if (!response.ok) {
            throw new Error(
                "Backend unavailable"
            );
        }

        backendStatus.textContent =
            "● Backend connected";

        backendStatus.className =
            "backend-status connected";

    }
    catch (error) {

        backendStatus.textContent =
            "● Backend unavailable";

        backendStatus.className =
            "backend-status disconnected";
    }
}


async function askAgent() {

    const owner =
        ownerInput.value.trim();

    const repo =
        repoInput.value.trim();

    const query =
        queryInput.value.trim();


    if (!owner) {

        alert(
            "Please enter the GitHub repository owner."
        );

        return;
    }


    if (!repo) {

        alert(
            "Please enter the GitHub repository name."
        );

        return;
    }


    if (!query) {

        return;
    }


    addMessage(
        "user",
        query
    );


    const historyForRequest =
        [...conversationHistory];


    conversationHistory.push({
        role: "user",
        content: query,
    });


    queryInput.value = "";

    setLoading(true);


    try {

        animateExecution();


        const response =
            await fetch(
                "/api/ask",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json",
                    },

                    body: JSON.stringify({
                        owner: owner,
                        repo: repo,
                        query: query,
                        history:
                            historyForRequest,
                    }),
                }
            );


        const data =
            await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail ||
                "Agent request failed."
            );
        }


        addMessage(
            "assistant",
            data.response
        );


        conversationHistory.push({
            role: "assistant",
            content: data.response,
        });


        applyServerExecution(
            data.execution_steps
        );

    }
    catch (error) {

        addMessage(
            "assistant",
            `Error: ${error.message}`
        );


        updateExecutionNode(
            "Tool Result",
            "error",
            error.message
        );

    }
    finally {

        setLoading(false);
    }
}


askButton.addEventListener(
    "click",
    askAgent
);


queryInput.addEventListener(
    "keydown",
    (event) => {

        if (
            event.key === "Enter" &&
            !event.shiftKey
        ) {

            event.preventDefault();

            askAgent();
        }
    }
);


document
    .querySelectorAll(".quick-question")
    .forEach((button) => {

        button.addEventListener(
            "click",
            () => {

                queryInput.value =
                    button.dataset.question;

                queryInput.focus();
            }
        );

    });


clearChatButton.addEventListener(
    "click",
    () => {

        conversationHistory = [];

        messagesContainer.innerHTML = `
            <div class="empty-state">

                <div class="empty-icon">
                    ✦
                </div>

                <h2>
                    Ask your GitHub repository
                </h2>

                <p>
                    Ask questions about branches,
                    pull requests, commits,
                    contributors and repository activity.
                </p>

            </div>
        `;

        resetExecution();
    }
);


ownerInput.addEventListener(
    "change",
    () => {
        conversationHistory = [];
    }
);


repoInput.addEventListener(
    "change",
    () => {
        conversationHistory = [];
    }
);


checkBackend();