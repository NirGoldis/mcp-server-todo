# MCP Server Todo

An MCP (Model Context Protocol) server for todo management.

## Getting Started

### Prerequisites

- Python 3.13 or higher
- Git
- GitHub account

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/mcp-server-todo.git
cd mcp-server-todo
```

2. Install dependencies:
```bash
pip install -e .
```

## Uploading to GitHub

### Initial Setup (First Time Only)

1. **Create a repository on GitHub**:
   - Go to [GitHub.com](https://github.com)
   - Click the "+" icon in the top right and select "New repository"
   - Name it `mcp-server-todo`
   - Add a description: "An MCP server for todo management"
   - Choose "Public" or "Private"
   - Do NOT initialize with README, .gitignore, or license (we'll add these locally)
   - Click "Create repository"

2. **Initialize Git locally**:
```bash
cd d:\Niro\python_projects\todo\mcp-server-todo
git init
git add .
git commit -m "Initial commit"
```

3. **Connect to GitHub**:
```bash
git remote add origin https://github.com/yourusername/mcp-server-todo.git
git branch -M main
git push -u origin main
```

### Pushing Updates

After making changes to your project:

```bash
# Stage changes
git add .

# Commit with a descriptive message
git commit -m "Your commit message here"

# Push to GitHub
git push
```

### Using SSH (Recommended for Future Use)

For easier authentication without entering credentials each time:

1. **Generate SSH key** (if you don't have one):
```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

2. **Add SSH key to GitHub**:
   - Copy your public key: `cat ~/.ssh/id_ed25519.pub`
   - Go to GitHub Settings → SSH and GPG keys → New SSH key
   - Paste and save

3. **Update remote URL to use SSH**:
```bash
git remote set-url origin git@github.com:yourusername/mcp-server-todo.git
```

## Project Structure

```
mcp-server-todo/
├── main.py           # Main application entry point
├── pyproject.toml    # Project configuration and dependencies
└── README.md         # This file
```

## Development

To run the server:
```bash
python main.py
```

## License

Add your license information here.
