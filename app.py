import streamlit as st
import cv2
import numpy as np
import pickle
import mediapipe as mp
import speech_recognition as sr
import sounddevice as sd
import scipy.io.wavfile as wav
import os
from streamlit_webrtc import webrtc_streamer, VideoTransformerBase

# Load trained sign language model
with open('model1.pickle', 'rb') as f:
    model = pickle.load(f)

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

hands = mp_hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.3)

# Gesture recognition function
class SignLanguageTransformer(VideoTransformerBase):
    def transform(self, frame):
        img = frame.to_ndarray(format="bgr24")
        data_aux = []
        x_, y_ = [], []

        frame_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(frame_rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    img, hand_landmarks, mp_hands.HAND_CONNECTIONS,
                    mp_drawing_styles.get_default_hand_landmarks_style(),
                    mp_drawing_styles.get_default_hand_connections_style()
                )

                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    x_.append(x)
                    y_.append(y)

                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    data_aux.append(x - min(x_))
                    data_aux.append(y - min(y_))

                if len(data_aux) == model.n_features_in_:
                    prediction = model.predict([np.asarray(data_aux)])
                    predicted_word = prediction[0]
                    cv2.putText(img, predicted_word, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2, cv2.LINE_AA)

        return img

# Speech-to-Text functions
def record_audio(filename="output.wav", duration=5, samplerate=44100):
    st.write("Recording audio... Speak now!")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()
    wav.write(filename, samplerate, audio)
    return filename

def recognize_speech_from_file(filename):
    recognizer = sr.Recognizer()
    with sr.AudioFile(filename) as source:
        st.write("Processing audio for speech recognition...")
        audio_data = recognizer.record(source)
        try:
            return recognizer.recognize_google(audio_data).lower()
        except sr.UnknownValueError:
            st.error("Could not understand the audio.")
        except sr.RequestError as e:
            st.error(f"Speech recognition request error: {e}")
    return None

# Sign-to-Text & Sign-to-Speech
import pyttsx3
tts_engine = pyttsx3.init()

def text_to_speech(text):
    tts_engine.say(text)
    tts_engine.runAndWait()

# Text-to-Sign Video Mapping
gesture_video_path = "D:/MY FILES/My Coding Projects/Sign language Project/My-Sign-Language-Project/Sign videos"
gesture_mapping = {
    "Bad": f"{gesture_video_path}/Bad.mp4",
    "thank you": f"{gesture_video_path}/Thank you.mp4",
    "welcome": f"{gesture_video_path}/Welcome.mp4",
    "how are you": f"{gesture_video_path}/How are you.mp4",
}

def play_video(video_path):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        st.error(f"Error: Could not open video {video_path}")
        return
    stframe = st.empty()
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        stframe.image(frame, channels="RGB")
    cap.release()

# Streamlit App
def main():
    st.title("Bidirectional Sign Language Translator")
    mode = st.sidebar.selectbox("Choose a Mode", ["Speech-to-Text", "Speech-to-Sign", "Text-to-Sign", "Gesture Recognition"])

    if mode == "Speech-to-Text":
        st.header("Speech-to-Text")
        if st.button("Start Recording"):
            audio_filename = record_audio()
            recognized_text = recognize_speech_from_file(audio_filename)
            if recognized_text:
                st.write(f"Recognized Text: {recognized_text}")

    elif mode == "Speech-to-Sign":
        st.header("Speech-to-Sign")
        if st.button("Start Recording"):
            audio_filename = record_audio()
            command = recognize_speech_from_file(audio_filename)
            if command in gesture_mapping:
                st.write(f"Playing video for: {command}")
                play_video(gesture_mapping[command])
            else:
                st.error("No matching sign found for spoken word.")

    elif mode == "Text-to-Sign":
        st.header("Text-to-Sign")
        user_input = st.text_input("Enter text to translate to sign")
        if user_input and st.button("Translate"):
            if user_input in gesture_mapping:
                st.write(f"Playing video for: {user_input}")
                play_video(gesture_mapping[user_input])
            else:
                st.error("No matching sign found for the entered text.")

    elif mode == "Gesture Recognition":
        st.header("Gesture Recognition")
        st.write("Using WebRTC for real-time webcam gesture recognition")
        webrtc_streamer(key="sign-language-camera", video_transformer_factory=SignLanguageTransformer)

if __name__ == "__main__":
    main()
