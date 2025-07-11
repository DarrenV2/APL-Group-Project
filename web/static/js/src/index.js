import editor from "./editor.js";

document.querySelector("form#uploadForm").addEventListener("submit", async (event) => {
    event.preventDefault()

    const file = document.querySelector("input[name=inputFile]").files[0]
    const formData = new FormData()
    formData.append("inputFile", file)

    const code = await fetch("/upload-code", {
        method: "POST",
        body: formData,
    }).then(res => res.text())

    editor.setValue(code)
})

const runButton = document.querySelector("button#run-button")
runButton.addEventListener("click", async () => {
    const code = editor.getValue()

    runButton.disabled = true

    const formData = new FormData()
    formData.append("code", code)

    const { success, response } = await fetch("/run-code", {
        method: "POST",
        body: formData
    }).then(res => res.json())

    if (!success) {
        return
    }

    document.querySelector("#output-area").value = response.output
    document.querySelector("#tokens-area").value = response.tokens
    document.querySelector("#tree-area").value = response.parseTree

    runButton.disabled = false
})