# Language Translator App

A modern, web-based language translation application built with Flask and powered by Google Translate. Supports auto-detection of source language and translation to 100+ languages.

## 🌟 Features

- **Multi-language Support**: Translate text between 100+ languages
- **Auto-detection**: Automatically detect the source language using language detection
- **Responsive Design**: Modern UI inspired by Google Translate with a clean, intuitive interface
- **Real-time Translation**: Get instant translations via AJAX API calls
- **Language Switching**: Easy-to-use language selection buttons
- **Swap Languages**: Quick toggle between source and target languages

## 🛠 Tech Stack

### Backend
- **Python 3.8+**
- **Flask** - Web framework for routing and serving the app
- **deep-translator** - Google Translate API wrapper for translations and language detection

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with CSS variables and Flexbox
- **JavaScript (Vanilla)** - Client-side logic and API communication
- **Google Fonts** - Google Sans and Roboto font families

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (for version control)

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/language-translator.git
   cd language-translator
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in browser**
   - Navigate to `http://localhost:5000` in your web browser

## 📚 Project Structure

```
├── app.py                  # Flask application and API routes
├── templates/
│   └── translator.html     # Frontend UI
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🔌 API Endpoints

### GET `/`
Returns the main translator UI.

### POST `/translate`
Translates text from source language to target language.

**Request Body:**
```json
{
  "text": "Hello, how are you?",
  "src": "auto",
  "tgt": "es"
}
```

**Response:**
```json
{
  "translation": "Hola, ¿cómo estás?",
  "detected": "en"
}
```

### GET `/languages`
Returns a list of all supported languages with their codes.

**Response:**
```json
[
  {"name": "English", "code": "en"},
  {"name": "Spanish", "code": "es"},
  {"name": "French", "code": "fr"},
  ...
]
```

## 🚀 Usage

1. Open the app in your browser at `http://localhost:5000`
2. Enter text in the left text area
3. Select source and target languages from the language buttons
4. Click the translate button or let auto-translation trigger
5. View the translated text in the right panel
6. Use the swap button to reverse source and target languages

## 📋 Requirements

All Python dependencies are listed in `requirements.txt`:

```
Flask>=2.0.0
deep-translator>=1.11.0
```

To generate/update requirements:
```bash
pip freeze > requirements.txt
```

## 🐙 Adding to GitHub

### Initial Setup

1. **Create a GitHub Repository**
   - Go to https://github.com/new
   - Name your repository (e.g., `language-translator`)
   - Add description: "A modern language translator web app using Flask and Google Translate"
   - Choose Public or Private
   - Do NOT initialize with README (you already have one)
   - Click "Create repository"

2. **Initialize Git in your local project** (if not already done)
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Language translator app"
   ```

3. **Add remote repository**
   ```bash
   git remote add origin https://github.com/yourusername/language-translator.git
   git branch -M main
   git push -u origin main
   ```

### Files to Include in Repository

- ✅ `app.py` - Main application file
- ✅ `templates/translator.html` - Frontend template
- ✅ `requirements.txt` - Python dependencies
- ✅ `README.md` - Documentation
- ❌ `venv/` or `env/` - Add to `.gitignore`
- ❌ `__pycache__/` - Add to `.gitignore`
- ❌ `*.pyc` - Add to `.gitignore`

### Create `.gitignore`

Create a file named `.gitignore` in the project root:

```
# Virtual Environment
venv/
env/
ENV/
*.venv

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
*.egg
*.egg-info/
dist/
build/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Environment variables
.env
.env.local
```

### Push Updates

After making changes:
```bash
git add .
git commit -m "Description of changes"
git push origin main
```

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🔗 Resources & Dependencies

- [Flask Documentation](https://flask.palletsprojects.com/)
- [deep-translator GitHub](https://github.com/nidhaloff/deep_translator)
- [Google Translate API](https://translate.google.com/)
- [Python Documentation](https://docs.python.org/3/)

## 🐛 Troubleshooting

### Issue: ModuleNotFoundError for deep_translator or Flask
**Solution**: Make sure virtual environment is activated and dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: Port 5000 already in use
**Solution**: Change the port in `app.py`:
```python
if __name__ == "__main__":
    app.run(debug=True, port=5001)
```

### Issue: Translation not working
**Solution**: Ensure you have internet connection (Google Translate API requires it)

## 📧 Support

For issues or questions, please create an issue in the GitHub repository.

---

**Happy Translating!** 🌍✨
