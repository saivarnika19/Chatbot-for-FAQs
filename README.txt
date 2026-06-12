# FAQ CHATBOT

## Project Description:

This project is an FAQ (Frequently Asked Questions) Chatbot developed using Python and Streamlit. The application allows users to ask questions and receive relevant answers from a predefined set of frequently asked questions. The chatbot uses TF-IDF vectorization and cosine similarity to identify and display the most appropriate response.

## Technologies Used:

1. Python
2. Streamlit
3. Scikit-learn
4. Visual Studio Code (VS Code)

## Project Files:

1. faq_chatbot.py    - Main application file
2. README.txt        - Project documentation

## Prerequisites:

Before running the application, ensure that Python is installed on your system.

## Required Libraries:

Install the required libraries using the following commands:

py -m pip install streamlit
py -m pip install scikit-learn

## How to Run the Project:

1. Open Visual Studio Code.

2. Select File -> Open Folder.

3. Open the "FAQ Chatbot" project folder.

4. Open a new terminal in VS Code.

5. Navigate to the project directory if required.

6. Run the application using the command:

   py -m streamlit run faq_chatbot.py

7. A browser window will automatically open displaying the chatbot interface.

## Features:

1. Accepts user questions through a text input field.
2. Matches user queries with predefined FAQs.
3. Displays relevant answers instantly.
4. Provides a simple and user-friendly interface.
5. Displays an appropriate message when no matching answer is found.

## Sample Usage:

User Question:
What is Python?

Chatbot Response:
Python is a programming language.

User Question:
What is AI?

Chatbot Response:
Artificial Intelligence is the simulation of human intelligence.

## Note:

If the command "streamlit run faq_chatbot.py" does not work, use:

py -m streamlit run faq_chatbot.py

This is because Streamlit may not be added to the Windows PATH environment variable.

## Developed Using:

Python + Streamlit + Scikit-learn
