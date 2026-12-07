<div align="center">

# 🤟 Bidirectional Sign Language Translator

### Bridging the communication gap between the hearing and non-hearing communities

A real-time translator that turns **sign gestures into text and speech**, and **text or speech back into sign visuals**, so that conversation can flow in both directions.

![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?logo=opencv&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras-FF6F00?logo=tensorflow&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue)

<img width="800" alt="Sign Language Translator preview" src="https://github.com/user-attachments/assets/d95e5a9f-8695-423b-9153-f42e80840cf8" />

</div>

---

## 🌟 Overview

Many Deaf and hard-of-hearing people rely on sign language, while most hearing people do not know it. This gap affects education, healthcare and everyday life.

This project explores a **two-way** solution. Most tools translate only in one direction, but conversation needs both:

| Direction | What happens |
|---|---|
| 🤟 → 💬 **Sign to text** | The camera reads a sign gesture and shows it as written text. |
| 🤟 → 🔊 **Sign to voice** | The recognised text is spoken aloud. |
| 💬 / 🎤 → 🤟 **Text or voice to sign** | Typed or spoken words are shown as visual signs. |

---

## ✨ Features

- 🎥 **Real-time gesture recognition:** machine learning models classify gestures from live camera frames.
- 💬 **Sign-to-text translation:** gestures become readable text.
- 🔊 **Sign-to-voice translation:** recognised gestures are spoken using text-to-speech.
- 🎤 **Text and voice-to-sign translation:** written or spoken language is converted into visual sign representations.
- 🧩 **User-friendly interface:** simple enough for people with no technical background.
- 📈 **Scalable design:** can be extended with more gestures and other sign languages.

---

## 🏗️ How It Works

```mermaid
flowchart LR
    subgraph S2T["🤟 Sign to text and voice"]
        direction LR
        A[📷 Camera] --> B[OpenCV<br/>detection and<br/>image processing]
        B --> C[TensorFlow / Keras<br/>gesture classifier]
        C --> D[💬 Text output]
        D --> E[🔊 Text-to-speech<br/>pyttsx3]
    end
    subgraph T2S["💬 Text and voice to sign"]
        direction LR
        F[⌨️ Typed text] --> H[Text]
        G[🎤 Speech<br/>SpeechRecognition] --> H
        H --> I[🤟 Sign visuals]
    end
```

---

## 📸 Screenshots

<!-- Paths are relative to the repo root. Check that the "Sign Pictures" folder is in the same repo as this README. -->

**Real-time gesture recognition converting signs to text**

<p align="center">
  <img src="Sign%20Pictures/Screenshot%202025-03-17%20173128.png" alt="Gesture recognition screenshot 1" width="48%"/>
  <img src="Sign%20Pictures/Screenshot%202025-03-17%20171937.png" alt="Gesture recognition screenshot 2" width="48%"/>
</p>

**Gesture samples**

<p align="center">
  <img src="Sign%20Pictures/1736233002952.jpg" width="19%"/>
  <img src="Sign%20Pictures/1736233002961.jpg" width="19%"/>
  <img src="Sign%20Pictures/1736233002971.jpg" width="19%"/>
  <img src="Sign%20Pictures/1736233003077.jpg" width="19%"/>
  <img src="Sign%20Pictures/1736233003091.jpg" width="19%"/>
</p>

---

## 🎬 Demo Videos

GitHub plays videos on their own page, so click a link to watch.

**Sign to text (real-time recognition)**
- [Demo 1](Sign%20Videos/VID_20250107_120747.mp4)
- [Demo 2](Sign%20Videos/VID_20250107_120933.mp4)
- [Demo 3](Sign%20Videos/VID_20250107_122303.mp4)

**Voice to sign (spoken phrase shown as signs)**
- [Thank you](Sign%20Videos/Thank%20you.mp4)
- [What is your name](Sign%20Videos/What%20is%20your%20name.mp4)

---

## 🧭 Research Context

This project is my practical entry point into a larger question: **how can AI make communication between signing and non-signing people accessible, accurate and fair?**

### Open questions this work points to

- How well do recognition models cope with different signers, skin tones, backgrounds and lighting?
- How can the vocabulary grow from single gestures to continuous, grammatical signing?
- How should Deaf and hard-of-hearing users be involved in designing and judging the tool?
- Where is such a tool helpful, for example in education, and where must it not replace human interpreters?
- How can the system be adapted to other sign languages with little training data?

> 📌 **Status:** a working prototype. I have not yet run a formal evaluation or user study, so no accuracy figures are reported here.

---

## 🔧 Technologies Used

| Technology | Used for |
|---|---|
| 🐍 **Python** | Core programming language |
| 👁️ **OpenCV** | Real-time gesture detection and image processing |
| 🧠 **TensorFlow / Keras** | Gesture recognition models |
| 🗣️ **SpeechRecognition, pyttsx3** | Voice input and text-to-speech output |

---

## 🚀 Installation and Setup

**1. Clone the repository**
```bash
git clone https://github.com/ezrayalley/Sign-Language-Translator.git
cd Sign-Language-Translator
```

**2. Install dependencies** (Python 3.7 or newer)
```bash
pip install -r requirements.txt
```

**3. Run the application**
```bash
python main.py
```

**4. Optional voice features**
```bash
pip install pyttsx3 SpeechRecognition
```

### Usage
- **Input modes:** perform sign gestures in front of the camera, or use text or voice input to translate into signs.
- **Output modes:** text on screen, or spoken output.

---

## 🎓 Example Use Cases

1. 🏫 **Education:** helping students and teachers communicate.
2. ♿ **Accessibility:** supporting people with hearing impairments in daily interactions.
3. 📖 **Learning resource:** helping sign language learners practise gestures.

---

## ⚠️ Limitations

- **Limited vocabulary:** it recognises the gestures it was trained on, not full sign language grammar.
- **Not yet evaluated:** no formal accuracy testing across users and conditions.
- **Conditions matter:** camera quality, lighting and background can affect recognition.
- **Not a replacement for interpreters:** it is an assistive prototype.

---

## 🔮 Future Work

- 📊 Evaluate accuracy across signers and conditions
- 🗣️ Move from single gestures to continuous signing
- 🤝 Co-design and test with Deaf and hard-of-hearing users
- 🌍 Add more sign languages and a larger vocabulary
- 📱 Run on mobile devices

---

## 🤝 Contributing

Contributions are welcome!

```bash
git checkout -b feature-name
git commit -m "Add feature: feature-name"
git push origin feature-name
```
Then open a pull request.

---

## 📜 License

This project is licensed under the [MIT License](MIT%20License.txt). You may use, modify and distribute it with proper credit.

---

## 📬 Contact

**Ezra Yalley**

- 📧 **Email:** [ezra.yalley@gmail.com](mailto:ezra.yalley@gmail.com)
- 🐙 **GitHub:** [@ezrayalley](https://github.com/ezrayalley)

---

<div align="center">

🌟 *Thank you for checking out the project. I hope it helps break communication barriers and foster inclusion.* 🌟

</div>
