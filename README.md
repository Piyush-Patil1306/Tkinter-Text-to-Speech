# 🗣️ Tkinter Text-to-Speech

A simple **Text-to-Speech desktop application** built with Python, Tkinter, and Google Text-to-Speech (`gTTS`).

Type any sentence into the text box, click **Play**, and the application converts the text into speech, saves it as an MP3 file, and plays it automatically.

## ✨ Features

* 📝 Enter custom text
* 🔊 Convert text to speech using `gTTS`
* 💾 Automatically saves the speech as `speech.mp3`
* ▶️ Automatically plays the generated MP3
* 🖥️ Simple Tkinter GUI
* 🌙 Clean dark-themed interface
* 💻 Designed for Windows

## 🛠️ Technologies Used

* **Python**
* **Tkinter** — GUI
* **gTTS** — Text-to-Speech
* **OS** — Used to open and play the generated MP3 on Windows

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Piyush-Patil1306/Tkinter-Text-to-Speech.git
cd Tkinter-Text-to-Speech
```

### 2. Install gTTS

```bash
pip install gTTS
```

## 🚀 Running the Application

Run the Python file:

```bash
python main.py
```

Type your sentence into the text box and click **▶ Play**.

The application will:

1. Convert your text to speech.
2. Save the audio as `speech.mp3`.
3. Open the MP3 using your default Windows audio player.

## 📁 Project Structure

```text
Tkinter-Text-to-Speech/
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## ⚠️ Note

`gTTS` requires an **active internet connection** because the text-to-speech conversion is performed through Google's text-to-speech service.

## 📸 Preview

<img width="497" height="376" alt="image" src="https://github.com/user-attachments/assets/4536ce2b-f89f-46a7-80d8-e1d9cc43c43c" />

## 📄 License

This project is open source.
