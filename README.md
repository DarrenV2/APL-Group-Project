# APL-Group-Project

A project to develop a new programming language to perform arithmetic expressions with correct operator precedence (PEMDAS/BODMAS)

## Project Overview

This project implements a custom programming language with:

- Lexical analysis (tokenization)
- Syntax parsing with operator precedence
- Interpreter with variable scoping
- Web-based IDE with real-time code execution
- AI-powered code explanation

## Requirements

- Python 3.12+
- Node.js >= 18
- pip (Python package manager)

## Installation & Setup

### 1. Install Python Dependencies

```bash
# Install required Python packages
pip install -r requirements.txt
```

### 2. Install Node.js Dependencies

```bash
# Navigate to the frontend directory
cd web/static/js

# Install Node.js dependencies
npm install

# Build the frontend bundle
npm run dev
```

### 3. Run the Application

```bash
# From the project root directory
python -m web.app
```

The web application will be available at: `http://127.0.0.1:5000`

## Project Structure

```
Apl_Group_Project/
├── lexer.py              # Lexical analyzer (tokenizer)
├── parser.py             # Syntax parser with operator precedence
├── interpreter.py        # Code interpreter with scoping
├── requirements.txt      # Python dependencies
├── web/
│   ├── app.py           # Flask web server
│   ├── static/          # Frontend assets
│   └── templates/       # HTML templates
└── README.md            # This file
```
