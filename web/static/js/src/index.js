import editor from "./editor.js";

document
  .querySelector("form#uploadForm")
  .addEventListener("submit", async (event) => {
    event.preventDefault();

    const file = document.querySelector("input[name=inputFile]").files[0];
    const formData = new FormData();
    formData.append("inputFile", file);

    const code = await fetch("/upload-code", {
      method: "POST",
      body: formData,
    }).then((res) => res.text());

    editor.setValue(code);
  });

const runButton = document.querySelector("button#run-button");
runButton.addEventListener("click", async () => {
  const code = editor.getValue();

  // Clear previous error messages
  const errorArea = document.querySelector("#error-area");
  errorArea.style.display = "none";
  errorArea.textContent = "";

  runButton.disabled = true;

  // Show loading message for AI explanation
  document.querySelector("#ai-area").value = "Generating AI explanation...";

  const formData = new FormData();
  formData.append("code", code);

  const response = await fetch("/run-code", {
    method: "POST",
    body: formData,
  }).then((res) => res.json());

  if (response.success) {
    document.querySelector("#output-area").value = response.response.output;
    document.querySelector("#tokens-area").value = response.response.tokens;
    document.querySelector("#tree-area").value = response.response.parseTree;
    document.querySelector("#ai-area").value =
      response.response.ai_explanation || "AI explanation not available";
  } else {
    // Handle error case
    document.querySelector("#output-area").value =
      "Error occurred during execution";
    document.querySelector("#tokens-area").value = "";
    document.querySelector("#tree-area").value = "";
    document.querySelector("#ai-area").value =
      response.ai_explanation || "AI explanation not available";

    // Show error message
    const errorArea = document.querySelector("#error-area");
    errorArea.textContent = `Error: ${response.error}`;
    errorArea.style.display = "block";
  }

  runButton.disabled = false;
});
