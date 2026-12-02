Discord Sprache Bot

Description:
An instant-response Discord bot designed to facilitate language practice in specific aspects. Users can input their target language, proficiency level, and aspect to practice, and the bot will generate multiple-choice questions based on those parameters. The bot interacts with the ChatGPT API to obtain questions and answers, providing feedback to users based on their responses.

Features:
- Users input language, proficiency level, and aspect/topic to practice.
- Bot generates multiple-choice questions using the ChatGPT API.
- Users can answer questions multiple times until correct, with realtime feedback provided by the bot.
- Users can request explanations, move to the next question, or change input parameters.

ChatGPT API Integration:
- Utilizes OpenAI API to generate questions and answers.
- Implements a repeatable script with variables for language, proficiency, and topic.

Data Storage:
- User preferences are saved in JSON format.
- User performance data is saved in CSV format, including user ID, language, proficiency level, topic, attempts until correct, and timestamp of question asked.

Notes:
- Written in Python.
- User preferences are stored in JSON files.
- User performance data to be stored in CSV files for scalability and ease of analysis.

How to Use:
- Invite the bot to your Discord server.
- Use commands to set language, proficiency level, and topic.
- Start practicing by answering multiple-choice questions.
- Request explanations, move to the next question, or adjust input parameters as needed.

Technologies Used:
- Python
- Discord API
- OpenAI API

Contributors:
John Riecken

License:
This project is not yet licensed under John Riecken. The LICENSE file will show more details when written.

Acknowledgements:
OpenAI
Discord
