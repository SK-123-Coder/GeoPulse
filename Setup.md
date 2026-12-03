# Python Project Setup & Run Guide

This guide explains how to set up, configure, install dependencies, and run a Python project locally using a virtual environment.

## 1. Clone or Open Project

First, navigate to your project directory using the terminal or command prompt.

```bash
cd my_project
```

**Description:**
- `cd` stands for Change Directory.
- It moves the terminal's current working location to the specified project folder.
- Make sure you are inside the root directory of your Python project before executing the following commands.

If you are cloning a project from GitHub, use:

```bash
git clone <repository-url>
cd <project-folder>
```

## 2. Create a Virtual Environment

Create an isolated Python environment for your project.

```bash
python -m venv venv
```

**Description:**

- `python` invokes the Python interpreter.
- `-m` executes a Python module as a script.
- `venv` is Python's built-in module for creating virtual environments.
- The second `venv` is the directory name where the virtual environment will be created.

**Why do we need a virtual environment?**

A virtual environment provides an isolated environment for installing project dependencies.

For example:
- Project A requires Django 4.
- Project B requires Django 5.

Installing both versions globally can create dependency conflicts. Virtual environments allow each project to maintain its own dependencies independently.

## 3. Activate Virtual Environment

After creating the virtual environment, activate it before installing dependencies or running your application.

**Windows (Command Prompt / PowerShell):**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Description:**

Activation configures your terminal session to use the Python interpreter and package installer associated with the virtual environment.

After successful activation, you will generally see `(venv)` at the beginning of your terminal prompt.

Example:

```bash
(venv) C:\Users\username\my_project>
```

**Note:** Activation is required in each new terminal session where you want to work with this environment.

## 4. Install Dependencies

Install all the Python packages required by the project.

```bash
pip install -r requirements.txt
```

**Description:**

- `pip` is Python's package installer.
- `install` instructs pip to install packages.
- `-r` tells pip to read package names and versions from a requirements file.
- `requirements.txt` contains the project's dependency list.

Example `requirements.txt`:

```txt
flask==3.0.0
requests==2.31.0
numpy==1.26.0
pandas==2.1.0
```

**Why is this important?**

It ensures that every developer can install the same dependency versions and run the project with a consistent environment.

Without this file, developers may need to identify and install packages manually.

## 5. Run Python Project

Once all dependencies are installed, execute the main Python file.

```bash
python main.py
```

**Description:**

- `python` invokes the Python interpreter from the active environment.
- `main.py` is the entry-point file of the application.
- Python executes the instructions defined in this file.

The entry point may initialize the application, load configurations, connect to databases, register routes, or execute the main business logic.

**Example project structure:**

```text
my_project/
│
├── venv/
├── main.py
├── requirements.txt
├── .gitignore
│
├── config/
│   └── settings.py
│
├── src/
│   └── app.py
│
└── README.md
```

Note: Your actual project structure may differ.

## 6. Deactivate Virtual Environment

When you finish working on your project, deactivate the virtual environment.

```bash
deactivate
```

**Description:**

- This command exits the currently activated virtual environment.
- Your terminal returns to the system's default Python environment.
- It does not delete the virtual environment or uninstall its packages.
- Your project files and installed dependencies remain unchanged.

You can activate the same environment again whenever needed.

## 7. Generate requirements.txt

If you install new packages while developing your project, update the dependency file.

```bash
pip freeze > requirements.txt
```

**Description:**

- `pip freeze` displays the installed packages and their exact versions in the active environment.
- `>` redirects the command output into a file.
- `requirements.txt` stores the generated dependency list.
- If the file already exists, its previous contents are overwritten.

**Example output:**

```txt
Flask==3.0.0
requests==2.31.0
numpy==1.26.0
```

**Important:** Run this command while your project's virtual environment is activated. Otherwise, it may include globally installed packages that your project does not need.

## 8. Configure .gitignore

Create a `.gitignore` file in the root directory of your project.

Add the following entries:

```gitignore
# Virtual environment
venv/
.venv/

# Python cache files
__pycache__/
*.py[cod]

# Environment variables
.env

# IDE configuration
.vscode/
.idea/

# Operating system files
.DS_Store
Thumbs.db
```

**Description:**

A `.gitignore` file tells Git which files and directories should not be tracked or committed to the repository.

For example:
- `venv/`: Avoid uploading the virtual environment because it can be recreated using the dependency file.
- `__pycache__/`: Excludes automatically generated Python cache files.
- `.env`: Prevents accidental exposure of environment variables and secrets.
- `.vscode/` and `.idea/`: Exclude editor-specific configuration files.

## 9. Complete Setup Workflow

Follow this sequence whenever you set up the project on a new machine.

```bash
# 1. Navigate to project
cd my_project

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment (Windows)
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run project
python main.py

# 6. Deactivate environment when finished
deactivate
```

For Linux/macOS, replace the activation command with:

```bash
source venv/bin/activate
```

## Best Practices

1. **Always use a virtual environment:** Keep project dependencies isolated.
2. **Maintain requirements.txt:** Update it whenever project dependencies change.
3. **Use .gitignore:** Never commit virtual environments, cache files, or sensitive configuration files.
4. **Pin dependency versions:** Specify package versions to improve consistency across environments.
5. **Use environment variables:** Store sensitive information such as API keys, database credentials, and secret keys in environment variables.
6. **Use a README.md file:** Document installation instructions, project requirements, configuration, and execution steps.
7. **Use the correct Python version:** Make sure the Python version is compatible with the project's dependencies.

---

**Conclusion:** This setup provides a clean and reproducible Python development environment. It helps developers manage dependencies, avoid version conflicts, and run the application consistently across different machines.