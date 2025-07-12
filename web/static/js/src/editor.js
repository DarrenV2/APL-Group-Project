import monaco from "monaco-editor"
import defaultCode from "./code.txt"

// Register a new language
monaco.languages.register({ id: "newLang" });

const keywords = [
    /make/,
    /begin/i,
    /end/,
    /if/,
    /then/,
    /else/,
    /while/,
    /for/,
    /in/,
    /break/,
    /continue/,
    /log/,
    /and/,
    /or/,
    /not/
]

const operators = [
    /\+=/, /-=/, /\*=/, /\/=/,
    />=/, /<=/, /==/, /!=/, />/, /</,
    /\+/, /-/, /\*/, /\//, /%/, /\^/,
    /=/,
]

// Register a tokens provider for the language
monaco.languages.setMonarchTokensProvider("newLang", {
    tokenizer: {
        root: [
            ...keywords.map(keyword => (
                [keyword, "keyword"]
            )),

            ...operators.map(op => (
                [op, "operator"]
            )),

            [/(true)|(false)/, "boolean"],
            [/#.*/, "comment"],
            [/(".*?")|('.*?')/, "string"]
        ],
    },
});

monaco.languages.setLanguageConfiguration("newLang", {
    autoClosingPairs: [{ open: "begin", close: "end" }],
    brackets: [["(", ")"]],
    folding: { markers: { start: /begin/, end: /end/ } },
})

// Define a new theme that contains only rules that match this language
monaco.editor.defineTheme("langTheme", {
    base: "vs",
    inherit: false,
    rules: [
        { token: "keyword", foreground: "0000ff" },
        { token: "boolean", foreground: "0000ff" },
        { token: "operator", foreground: "808080" },
        { token: "string", foreground: "a31515" },
        { token: "comment", foreground: "008000" }
    ],
    colors: {
        "editor.foreground": "#000000",
    },
});

// Create editor

const editor = monaco.editor.create(document.querySelector("#container"), {
    value: defaultCode,
    theme: "langTheme",
    language: "newLang",
    automaticLayout: true,
});

export default editor